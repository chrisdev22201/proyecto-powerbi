# -*- coding: utf-8 -*-
"""
Script completo para crear Power BI desde cero desde el archivo Excel
Procesa todas las hojas, genera CSVs, crea modelo, medidas y relaciones
"""
import pandas as pd
from datetime import datetime, timedelta
import os
import sys
import json

sys.stdout.reconfigure(encoding='utf-8')

# Configuración
EXCEL_FILE = 'Matriz_KPIs_Toledano_PTL-DRIVE.xlsb'
OUTPUT_DIR = 'datos_powerbi'
MODEL_FILE = 'PowerBI_Model_Completo.json'

def excel_serial_to_date(serial):
    """Convierte número serial de Excel a fecha"""
    if pd.isna(serial) or not isinstance(serial, (int, float)):
        return None
    try:
        return datetime(1899, 12, 30) + timedelta(days=int(serial))
    except:
        return None

def excel_time_to_time(fraction):
    """Convierte fracción decimal de Excel a hora"""
    if pd.isna(fraction) or not isinstance(fraction, (int, float)):
        return None
    try:
        total_seconds = fraction * 24 * 60 * 60
        hours = int(total_seconds // 3600)
        minutes = int((total_seconds % 3600) // 60)
        return f"{hours:02d}:{minutes:02d}"
    except:
        return None

def limpiar_ruta(ruta):
    """Limpia la ruta eliminando formato 01/01/"""
    if pd.isna(ruta):
        return None
    ruta_str = str(ruta).strip()
    if "/" in ruta_str:
        # Extraer solo después de la última barra
        partes = ruta_str.split("/")
        return partes[-1] if partes else ruta_str
    return ruta_str

def procesar_hoja(xl, sheet_name, header=0):
    """Procesa una hoja del Excel"""
    try:
        df = pd.read_excel(xl, sheet_name=sheet_name, header=header)
        
        # Filtrar filas vacías
        if 'Fecha' in df.columns:
            df = df[df['Fecha'].notna()]
            df['Fecha'] = df['Fecha'].apply(excel_serial_to_date)
        
        # Limpiar rutas si existe la columna
        if 'Ruta' in df.columns:
            df['Ruta'] = df['Ruta'].apply(limpiar_ruta)
        
        # Convertir horas si existen
        if 'Hora Llegada Real' in df.columns:
            df['Hora Llegada Real'] = df['Hora Llegada Real'].apply(excel_time_to_time)
        if 'Hora Salida Real' in df.columns:
            df['Hora Salida Real'] = df['Hora Salida Real'].apply(excel_time_to_time)
        
        return df
    except Exception as e:
        print(f"  ⚠️  Error al procesar {sheet_name}: {e}")
        return None

def crear_calendario():
    """Crea tabla de calendario"""
    start = datetime(2024, 1, 1)
    end = datetime(2025, 12, 31)
    dates = pd.date_range(start, end, freq='D')
    
    meses_es = {
        1: 'enero', 2: 'febrero', 3: 'marzo', 4: 'abril',
        5: 'mayo', 6: 'junio', 7: 'julio', 8: 'agosto',
        9: 'septiembre', 10: 'octubre', 11: 'noviembre', 12: 'diciembre'
    }
    
    calendario = pd.DataFrame({'Fecha': dates})
    calendario['Año'] = calendario['Fecha'].dt.year
    calendario['Mes'] = calendario['Fecha'].dt.month.map(meses_es)
    calendario['MesNum'] = calendario['Fecha'].dt.month
    calendario['Semana'] = calendario['Fecha'].dt.isocalendar().week
    calendario['Quincena'] = calendario['Fecha'].dt.day.apply(lambda x: 'Q1' if x <= 15 else 'Q2')
    calendario['DiaSemana'] = calendario['Fecha'].dt.strftime('%A')
    
    return calendario

def generar_modelo_json(tablas_procesadas):
    """Genera archivo JSON con el modelo completo"""
    modelo = {
        "name": "RG_Toledano_KPIs_Completo",
        "tables": [],
        "relationships": [],
        "calculatedColumns": [],
        "measures": []
    }
    
    # Agregar tablas
    for tabla_nombre, tabla_info in tablas_procesadas.items():
        if tabla_info['df'] is not None and not tabla_info['df'].empty:
            modelo["tables"].append({
                "name": tabla_nombre,
                "source": f"{OUTPUT_DIR}/{tabla_nombre}.csv",
                "columns": list(tabla_info['df'].columns),
                "rowCount": len(tabla_info['df'])
            })
    
    # Agregar Calendario
    modelo["tables"].append({
        "name": "Calendario",
        "source": f"{OUTPUT_DIR}/Calendario.csv",
        "isDateTable": True
    })
    
    # Agregar relaciones
    tablas_con_fecha = [t for t in modelo["tables"] if t["name"] != "Calendario"]
    for tabla in tablas_con_fecha:
        modelo["relationships"].append({
            "from": f"{tabla['name']}.Fecha",
            "to": "Calendario.Fecha",
            "cardinality": "manyToOne"
        })
    
    # Agregar columnas calculadas Clave
    for tabla in tablas_con_fecha:
        modelo["calculatedColumns"].append({
            "table": tabla['name'],
            "name": "Clave",
            "formula": f"VAR FechaTexto = IF(ISBLANK('{tabla['name']}'[Fecha]), \"\", FORMAT('{tabla['name']}'[Fecha], \"YYYY-MM-DD\"))\nVAR RutaTexto = IF(ISBLANK('{tabla['name']}'[Ruta]), \"\", TRIM('{tabla['name']}'[Ruta]))\nRETURN IF(FechaTexto = \"\" || RutaTexto = \"\", BLANK(), FechaTexto & \"_\" & RutaTexto)"
        })
    
    return modelo

def generar_script_power_query(tablas_procesadas):
    """Genera script Power Query M para cargar datos"""
    script = "// ===================================================\n"
    script += "// POWER QUERY M - Carga Automática desde Excel\n"
    script += "// ===================================================\n\n"
    
    excel_path = os.path.abspath(EXCEL_FILE).replace("\\", "\\\\")
    
    for tabla_nombre, tabla_info in tablas_procesadas.items():
        if tabla_info['df'] is not None:
            sheet_name = tabla_info.get('sheet_name', tabla_nombre)
            script += f"// Tabla: {tabla_nombre}\n"
            script += f"let\n"
            script += f"    Source = Excel.Workbook(File.Contents(\"{excel_path}\"), null, true),\n"
            script += f"    {tabla_nombre}_Sheet = Source{{[Item=\"{sheet_name}\",Kind=\"Sheet\"]}}[Data],\n"
            script += f"    PromoteHeaders = Table.PromoteHeaders({tabla_nombre}_Sheet, [PromoteAllScalars=true]),\n"
            script += f"    ChangedType = Table.TransformColumnTypes(PromoteHeaders, {{\n"
            script += f"        {{\"Fecha\", type date}}\n"
            script += f"    }})\n"
            script += f"in\n"
            script += f"    ChangedType\n\n"
    
    return script

def main():
    print("="*70)
    print("CREACIÓN COMPLETA DE POWER BI DESDE EXCEL")
    print("="*70)
    print()
    
    # Crear directorio de salida
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"✓ Creado directorio: {OUTPUT_DIR}")
    
    # Cargar Excel
    print(f"\n📂 Cargando archivo: {EXCEL_FILE}")
    if not os.path.exists(EXCEL_FILE):
        print(f"❌ Error: No se encontró el archivo {EXCEL_FILE}")
        return
    
    xl = pd.ExcelFile(EXCEL_FILE, engine='pyxlsb')
    print(f"✓ Hojas encontradas: {xl.sheet_names}")
    print()
    
    # Mapeo de hojas a nombres de tabla
    hojas_tablas = {
        'Puntualidad-Tripulación': 'Puntualidad',
        'Operativa-Ruta': 'Operativa_Ruta',
        'Merma': 'Merma',
        'Canastas': 'Canastas',
        'Incidencias-Tripulación': 'Incidencias'
    }
    
    tablas_procesadas = {}
    
    # Procesar cada hoja
    print("📊 Procesando hojas del Excel...")
    print()
    
    for sheet_name in xl.sheet_names:
        if sheet_name in hojas_tablas:
            tabla_nombre = hojas_tablas[sheet_name]
            print(f"  → {sheet_name} → {tabla_nombre}")
            df = procesar_hoja(xl, sheet_name, header=0)
            if df is not None and not df.empty:
                tablas_procesadas[tabla_nombre] = {
                    'df': df,
                    'sheet_name': sheet_name
                }
                print(f"     ✓ {len(df)} registros procesados")
            else:
                print(f"     ⚠️  Sin datos")
    
    # Crear calendario
    print("\n  → Creando Calendario...")
    calendario_df = crear_calendario()
    tablas_procesadas['Calendario'] = {
        'df': calendario_df,
        'sheet_name': None
    }
    print(f"     ✓ {len(calendario_df)} días generados")
    
    # Guardar CSVs
    print("\n💾 Guardando archivos CSV...")
    print()
    
    for tabla_nombre, tabla_info in tablas_procesadas.items():
        if tabla_info['df'] is not None:
            csv_path = os.path.join(OUTPUT_DIR, f"{tabla_nombre}.csv")
            tabla_info['df'].to_csv(csv_path, index=False, encoding='utf-8-sig')
            print(f"  ✓ {csv_path} ({len(tabla_info['df'])} registros)")
    
    # Generar modelo JSON
    print("\n📋 Generando modelo JSON...")
    modelo = generar_modelo_json(tablas_procesadas)
    with open(MODEL_FILE, 'w', encoding='utf-8') as f:
        json.dump(modelo, f, indent=2, ensure_ascii=False)
    print(f"  ✓ {MODEL_FILE}")
    
    # Generar script Power Query
    print("\n📝 Generando script Power Query M...")
    pq_script = generar_script_power_query(tablas_procesadas)
    with open('PowerQuery_Completo.pq', 'w', encoding='utf-8') as f:
        f.write(pq_script)
    print(f"  ✓ PowerQuery_Completo.pq")
    
    # Generar resumen
    print("\n" + "="*70)
    print("RESUMEN")
    print("="*70)
    print()
    print(f"✓ Archivos CSV generados: {len(tablas_procesadas)}")
    print(f"✓ Modelo JSON creado: {MODEL_FILE}")
    print(f"✓ Script Power Query creado: PowerQuery_Completo.pq")
    print()
    print("📋 Próximos pasos:")
    print("1. Abre Power BI Desktop")
    print("2. Obtener datos → Texto/CSV")
    print("3. Carga los archivos de la carpeta 'datos_powerbi'")
    print("4. Crea las columnas calculadas 'Clave' usando las fórmulas")
    print("5. Crea las relaciones con Calendario")
    print("6. Importa las medidas desde TODAS_LAS_MEDIDAS_POR_TABLA.dax")
    print()
    print("="*70)
    print("✅ PROCESO COMPLETADO")
    print("="*70)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

# -*- coding: utf-8 -*-
"""
Script para consolidar todas las hojas del Excel en una sola hoja
Organizado por Ruta y Fecha para facilitar el análisis en Power BI
"""
import pandas as pd
from datetime import datetime, timedelta
import os
import sys
import re
try:
    import openpyxl
    from openpyxl.utils import get_column_letter
except ImportError:
    openpyxl = None

sys.stdout.reconfigure(encoding='utf-8')

# Configuración
EXCEL_FILE = 'Matriz_KPIs_Toledano_PTL-DRIVE.xlsb'
OUTPUT_FILE = 'Matriz_KPIs_Toledano_CONSOLIDADO.xlsx'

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

def cargar_y_procesar_hoja(xl, sheet_name, header=0):
    """Carga y procesa una hoja del Excel"""
    try:
        # Leer con header=0 (primera fila tiene los nombres de columnas)
        df = pd.read_excel(xl, sheet_name=sheet_name, header=header)
        
        # Filtrar filas vacías (sin fecha)
        if 'Fecha' in df.columns:
            df = df[df['Fecha'].notna()]
            
            # Convertir fecha
            df['Fecha'] = df['Fecha'].apply(excel_serial_to_date)
            
            # Convertir horas si existen
            if 'Hora Llegada Real' in df.columns:
                df['Hora Llegada Real'] = df['Hora Llegada Real'].apply(excel_time_to_time)
            if 'Hora Salida Real' in df.columns:
                df['Hora Salida Real'] = df['Hora Salida Real'].apply(excel_time_to_time)
        
        return df
    except Exception as e:
        print(f"  ⚠️  Error al cargar {sheet_name}: {e}")
        import traceback
        traceback.print_exc()
        return None

def consolidar_datos():
    """Consolida todas las hojas en una sola tabla"""
    print("="*60)
    print("CONSOLIDACIÓN DE DATOS - MATRIZ KPIs TOLEDANO")
    print("="*60)
    print()
    
    # Cargar Excel
    print(f"📂 Cargando archivo: {EXCEL_FILE}")
    xl = pd.ExcelFile(EXCEL_FILE, engine='pyxlsb')
    print(f"✓ Hojas encontradas: {xl.sheet_names}")
    print()
    
    # Cargar cada hoja
    print("📊 Cargando hojas...")
    
    # 1. Puntualidad
    print("  1. Puntualidad-Tripulación...")
    puntualidad = cargar_y_procesar_hoja(xl, 'Puntualidad-Tripulación')
    if puntualidad is not None:
        print(f"     ✓ {len(puntualidad)} registros")
        print(f"     Columnas: {list(puntualidad.columns)[:5]}...")
    
    # 2. Operativa Ruta
    print("  2. Operativa-Ruta...")
    operativa = cargar_y_procesar_hoja(xl, 'Operativa-Ruta')
    if operativa is not None:
        print(f"     ✓ {len(operativa)} registros")
        print(f"     Columnas: {list(operativa.columns)[:5]}...")
    
    # 3. Merma
    print("  3. Merma...")
    merma = cargar_y_procesar_hoja(xl, 'Merma')
    if merma is not None:
        print(f"     ✓ {len(merma)} registros")
        print(f"     Columnas: {list(merma.columns)[:5]}...")
    
    # 4. Canastas
    print("  4. Canastas...")
    canastas = cargar_y_procesar_hoja(xl, 'Canastas')
    if canastas is not None:
        print(f"     ✓ {len(canastas)} registros")
        print(f"     Columnas: {list(canastas.columns)[:5]}...")
    
    # 5. Incidencias
    print("  5. Incidencias-Tripulación...")
    incidencias = cargar_y_procesar_hoja(xl, 'Incidencias-Tripulación')
    if incidencias is not None:
        print(f"     ✓ {len(incidencias)} registros")
        print(f"     Columnas: {list(incidencias.columns)[:5]}...")
    
    print()
    print("="*60)
    print("CONSOLIDANDO DATOS...")
    print("="*60)
    print()
    
    # Preparar datos para consolidación
    # Usaremos Fecha, Ruta, Chofer, Turno como claves comunes
    
    # Empezar con Operativa_Ruta como base (tiene más información común)
    print("📋 Usando Operativa-Ruta como tabla base...")
    consolidado = operativa.copy() if operativa is not None else pd.DataFrame()
    
    if consolidado.empty:
        print("  ❌ Error: No se pudo cargar Operativa-Ruta")
        return None
    
    # Normalizar tipos de datos en columnas clave
    def normalizar_tipos(df):
        """Normaliza tipos de datos en columnas clave para merge"""
        if df is None or df.empty:
            return df
        if 'Fecha' in df.columns:
            df['Fecha'] = pd.to_datetime(df['Fecha'], errors='coerce')
        if 'Ruta' in df.columns:
            df['Ruta'] = df['Ruta'].astype(str).replace('nan', None)
        if 'Chofer' in df.columns:
            df['Chofer'] = df['Chofer'].astype(str).replace('nan', None)
        if 'Turno' in df.columns:
            df['Turno'] = pd.to_numeric(df['Turno'], errors='coerce')
        return df
    
    consolidado = normalizar_tipos(consolidado)
    
    # Agregar prefijos a columnas para evitar conflictos
    print("🔗 Fusionando datos de otras hojas...")
    
    # Fusionar Puntualidad
    if puntualidad is not None and not puntualidad.empty:
        print("  → Fusionando Puntualidad...")
        puntualidad = normalizar_tipos(puntualidad)
        # Verificar que las columnas existan
        merge_cols = []
        if 'Fecha' in puntualidad.columns and 'Fecha' in consolidado.columns:
            merge_cols.append('Fecha')
        if 'Ruta' in puntualidad.columns and 'Ruta' in consolidado.columns:
            merge_cols.append('Ruta')
        # Agregar columnas adicionales si existen
        if 'Chofer' in puntualidad.columns and 'Chofer' in consolidado.columns:
            merge_cols.append('Chofer')
        if 'Turno' in puntualidad.columns and 'Turno' in consolidado.columns:
            merge_cols.append('Turno')
        
        if len(merge_cols) > 0:
            # Columnas de Puntualidad a agregar (excluyendo las comunes)
            cols_puntualidad = [c for c in puntualidad.columns if c not in merge_cols]
            
            # Hacer merge solo con columnas que existen
            consolidado = consolidado.merge(
                puntualidad[merge_cols + cols_puntualidad],
                on=merge_cols,
                how='outer',
                suffixes=('', '_punt')
            )
            print(f"     ✓ Fusionado: {len(consolidado)} registros")
        else:
            print(f"     ⚠️  No se encontraron columnas comunes para fusionar")
    
    # Fusionar Merma
    if merma is not None and not merma.empty:
        print("  → Fusionando Merma...")
        merma = normalizar_tipos(merma)
        merge_cols = []
        if 'Fecha' in merma.columns and 'Fecha' in consolidado.columns:
            merge_cols.append('Fecha')
        if 'Ruta' in merma.columns and 'Ruta' in consolidado.columns:
            merge_cols.append('Ruta')
        if 'Chofer' in merma.columns and 'Chofer' in consolidado.columns:
            merge_cols.append('Chofer')
        if 'Turno' in merma.columns and 'Turno' in consolidado.columns:
            merge_cols.append('Turno')
        
        if len(merge_cols) > 0:
            cols_merma = [c for c in merma.columns if c not in merge_cols]
            
            consolidado = consolidado.merge(
                merma[merge_cols + cols_merma],
                on=merge_cols,
                how='outer',
                suffixes=('', '_merma')
            )
            print(f"     ✓ Fusionado: {len(consolidado)} registros")
        else:
            print(f"     ⚠️  No se encontraron columnas comunes para fusionar")
    
    # Fusionar Canastas
    if canastas is not None and not canastas.empty:
        print("  → Fusionando Canastas...")
        canastas = normalizar_tipos(canastas)
        merge_cols = []
        if 'Fecha' in canastas.columns and 'Fecha' in consolidado.columns:
            merge_cols.append('Fecha')
        if 'Ruta' in canastas.columns and 'Ruta' in consolidado.columns:
            merge_cols.append('Ruta')
        if 'Chofer' in canastas.columns and 'Chofer' in consolidado.columns:
            merge_cols.append('Chofer')
        if 'Turno' in canastas.columns and 'Turno' in consolidado.columns:
            merge_cols.append('Turno')
        
        if len(merge_cols) > 0:
            cols_canastas = [c for c in canastas.columns if c not in merge_cols]
            
            consolidado = consolidado.merge(
                canastas[merge_cols + cols_canastas],
                on=merge_cols,
                how='outer',
                suffixes=('', '_can')
            )
            print(f"     ✓ Fusionado: {len(consolidado)} registros")
        else:
            print(f"     ⚠️  No se encontraron columnas comunes para fusionar")
    
    # Fusionar Incidencias (puede tener múltiples registros por fecha/ruta)
    if incidencias is not None and not incidencias.empty:
        print("  → Fusionando Incidencias...")
        incidencias = normalizar_tipos(incidencias)
        # Para incidencias, podemos agregar un contador o concatenar descripciones
        merge_cols = []
        if 'Fecha' in incidencias.columns and 'Fecha' in consolidado.columns:
            merge_cols.append('Fecha')
        if 'Ruta' in incidencias.columns and 'Ruta' in consolidado.columns:
            merge_cols.append('Ruta')
        if 'Chofer' in incidencias.columns and 'Chofer' in consolidado.columns:
            merge_cols.append('Chofer')
        
        if len(merge_cols) > 0:
            # Agrupar incidencias por fecha/ruta
            agg_dict = {}
            if 'Categoría' in incidencias.columns:
                agg_dict['Categoría'] = lambda x: '; '.join(x.dropna().astype(str).unique())
            if 'Descripción' in incidencias.columns:
                agg_dict['Descripción'] = lambda x: '; '.join(x.dropna().astype(str).unique())
            if 'Gravedad' in incidencias.columns:
                agg_dict['Gravedad'] = lambda x: '; '.join(x.dropna().astype(str).unique())
            if 'Evidencia' in incidencias.columns:
                agg_dict['Evidencia'] = lambda x: '; '.join(x.dropna().astype(str).unique())
            if 'Acción Correctiva' in incidencias.columns:
                agg_dict['Acción Correctiva'] = lambda x: '; '.join(x.dropna().astype(str).unique())
            
            if len(agg_dict) > 0:
                incidencias_agrupadas = incidencias.groupby(merge_cols).agg(agg_dict).reset_index()
                
                # Agregar contador de incidencias
                incidencias_agrupadas['Total_Incidencias'] = incidencias.groupby(merge_cols).size().values
                
                consolidado = consolidado.merge(
                    incidencias_agrupadas,
                    on=merge_cols,
                    how='outer',
                    suffixes=('', '_inc')
                )
                print(f"     ✓ Fusionado: {len(consolidado)} registros")
            else:
                print(f"     ⚠️  No se encontraron columnas de incidencias para agregar")
        else:
            print(f"     ⚠️  No se encontraron columnas comunes para fusionar")
    
    # Ordenar por Fecha y Ruta
    if 'Fecha' in consolidado.columns:
        consolidado = consolidado.sort_values(['Fecha', 'Ruta']).reset_index(drop=True)
    
    # Limpiar columnas duplicadas
    print()
    print("🧹 Limpiando datos...")
    # Eliminar columnas duplicadas (sufijos)
    cols_to_drop = [c for c in consolidado.columns if isinstance(c, str) and (c.endswith('_punt') or c.endswith('_merma') or c.endswith('_can') or c.endswith('_inc'))]
    consolidado = consolidado.drop(columns=cols_to_drop, errors='ignore')
    
    # Limpiar nombres de columnas (eliminar caracteres inválidos para Excel)
    print("  → Limpiando nombres de columnas...")
    import re
    def limpiar_nombre_columna(nombre):
        """Limpia nombres de columnas para que sean válidos en Excel"""
        nombre = str(nombre)
        # Eliminar caracteres especiales problemáticos
        nombre = re.sub(r'[\[\]%\/\\\*\?:\"]', '', nombre)
        nombre = nombre.replace('%', 'Porcentaje').replace('/', '_').replace('\\', '_')
        # Limitar longitud
        if len(nombre) > 31:
            nombre = nombre[:31]
        # Si está vacío, usar nombre genérico
        if not nombre or nombre.strip() == '':
            return 'Columna'
        return nombre.strip()
    
    consolidado.columns = [limpiar_nombre_columna(col) for col in consolidado.columns]
    
    # Verificar que no haya duplicados
    cols_unicas = []
    contador = {}
    for col in consolidado.columns:
        if col in contador:
            contador[col] += 1
            cols_unicas.append(f"{col}_{contador[col]}")
        else:
            contador[col] = 0
            cols_unicas.append(col)
    consolidado.columns = cols_unicas
    
    # Reordenar columnas: primero las comunes, luego las específicas
    columnas_comunes = ['Fecha', 'Año', 'Mes', 'Semana', 'Quincena', 'Coordinador', 'Turno', 'Ruta', 'Chofer', 'Ayudante']
    columnas_ordenadas = []
    
    # Agregar columnas comunes que existan
    for col in columnas_comunes:
        if col in consolidado.columns:
            columnas_ordenadas.append(col)
    
    # Agregar el resto de columnas
    for col in consolidado.columns:
        if col not in columnas_ordenadas:
            columnas_ordenadas.append(col)
    
    consolidado = consolidado[columnas_ordenadas]
    
    print(f"     ✓ Total de columnas: {len(consolidado.columns)}")
    print(f"     ✓ Total de registros: {len(consolidado)}")
    
    # Guardar resultado
    print()
    print("="*60)
    print("GUARDANDO ARCHIVO CONSOLIDADO...")
    print("="*60)
    print()
    
    # Guardar primero como CSV (más confiable)
    csv_output = OUTPUT_FILE.replace('.xlsx', '.csv')
    consolidado.to_csv(csv_output, index=False, encoding='utf-8-sig')
    print(f"✓ CSV guardado: {csv_output}")
    print(f"  Registros: {len(consolidado)}")
    print(f"  Columnas: {len(consolidado.columns)}")
    print("  (Listo para importar directamente en Power BI)")
    
    # Intentar guardar también en Excel
    try:
        with pd.ExcelWriter(OUTPUT_FILE, engine='openpyxl') as writer:
            consolidado.to_excel(writer, sheet_name='Datos_Consolidados', index=False)
            
            # Ajustar ancho de columnas
            worksheet = writer.sheets['Datos_Consolidados']
            for idx, col in enumerate(consolidado.columns, 1):
                try:
                    max_length = max(
                        consolidado[col].astype(str).map(len).max(),
                        len(str(col))
                    )
                    col_letter = openpyxl.utils.get_column_letter(idx)
                    worksheet.column_dimensions[col_letter].width = min(max_length + 2, 50)
                except:
                    pass
        
        print(f"✓ Excel guardado: {OUTPUT_FILE}")
        print(f"  Hoja: Datos_Consolidados")
    except Exception as e:
        print(f"⚠️  No se pudo guardar Excel: {e}")
        print("   El archivo CSV está disponible y es suficiente para Power BI")
    
    # Mostrar resumen de columnas
    print()
    print("📊 Columnas en el archivo consolidado:")
    for i, col in enumerate(consolidado.columns, 1):
        print(f"  {i:2d}. {col}")
    
    print()
    print("="*60)
    print("✅ CONSOLIDACIÓN COMPLETADA")
    print("="*60)
    print()
    print("Próximos pasos:")
    print("1. Abre el archivo Excel consolidado para revisar los datos")
    print("2. En Power BI:")
    print("   - Obtener datos → Archivo → Excel")
    print("   - Selecciona: Datos_Consolidados")
    print("   - O usa el CSV directamente: Texto/CSV")
    print("3. Crea tus visualizaciones usando todas las columnas disponibles")
    
    return consolidado

if __name__ == "__main__":
    try:
        resultado = consolidar_datos()
        if resultado is not None:
            print("\n✅ Proceso completado exitosamente")
        else:
            print("\n❌ Error en el proceso")
            sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

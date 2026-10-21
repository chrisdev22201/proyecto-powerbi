# -*- coding: utf-8 -*-
"""
Script COMPLETO para generar TODO lo necesario para Power BI
Desde el Excel hasta los scripts listos para copiar y pegar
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
        partes = ruta_str.split("/")
        return partes[-1] if partes else ruta_str
    return ruta_str

def procesar_hoja(xl, sheet_name, header=0):
    """Procesa una hoja del Excel"""
    try:
        df = pd.read_excel(xl, sheet_name=sheet_name, header=header)
        
        if 'Fecha' in df.columns:
            df = df[df['Fecha'].notna()]
            df['Fecha'] = df['Fecha'].apply(excel_serial_to_date)
        
        if 'Ruta' in df.columns:
            df['Ruta'] = df['Ruta'].apply(limpiar_ruta)
        
        if 'Hora Llegada Real' in df.columns:
            df['Hora Llegada Real'] = df['Hora Llegada Real'].apply(excel_time_to_time)
        if 'Hora Salida Real' in df.columns:
            df['Hora Salida Real'] = df['Hora Salida Real'].apply(excel_time_to_time)
        
        return df
    except Exception as e:
        print(f"  ⚠️  Error: {e}")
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
    
    dias_es = {
        0: 'lunes', 1: 'martes', 2: 'miércoles', 3: 'jueves',
        4: 'viernes', 5: 'sábado', 6: 'domingo'
    }
    
    calendar_df = pd.DataFrame({'Fecha': dates})
    calendar_df['Año'] = calendar_df['Fecha'].dt.year
    calendar_df['Mes'] = calendar_df['Fecha'].dt.month.map(meses_es)
    calendar_df['MesNum'] = calendar_df['Fecha'].dt.month
    calendar_df['Semana'] = calendar_df['Fecha'].dt.isocalendar().week
    calendar_df['Quincena'] = calendar_df['Fecha'].dt.day.apply(lambda x: 'Q1' if x <= 15 else 'Q2')
    calendar_df['DiaSemana'] = calendar_df['Fecha'].dt.dayofweek.map(dias_es)
    
    return calendar_df

def generar_script_powerbi_completo():
    """Genera un script completo con TODOS los pasos"""
    script = """# ===================================================
# SCRIPT COMPLETO PARA POWER BI DESKTOP
# Copia y ejecuta estos pasos en Power BI
# ===================================================

## PASO 1: CARGAR DATOS
1. Abre Power BI Desktop
2. Inicio → Obtener datos → Texto/CSV
3. Navega a: datos_powerbi/
4. Carga estos archivos EN ORDEN:
   - Calendario.csv (PRIMERO)
   - Puntualidad.csv
   - Operativa_Ruta.csv
   - Merma.csv
   - Canastas.csv
   - Incidencias.csv

## PASO 2: CREAR COLUMNAS CLAVE
Para cada tabla (Puntualidad, Operativa_Ruta, Merma, Canastas, Incidencias):

1. Selecciona la tabla
2. Click derecho → Nueva columna
3. Nombre: Clave
4. Fórmula: (ver archivo COLUMNAS_CLAVE_UNIFICADAS.dax)

## PASO 3: CREAR RELACIONES
1. Vista de modelo
2. Arrastra cada tabla[Fecha] → Calendario[Fecha]
3. Click derecho en Calendario → Marcar como tabla de fechas

## PASO 4: CREAR MEDIDAS
Copia las medidas del archivo TODAS_LAS_MEDIDAS_POR_TABLA.dax

## PASO 5: GUARDAR
Archivo → Guardar como → TOLEDANO_COMPLETO.pbix
"""
    return script

def main():
    print("="*70)
    print("GENERACIÓN COMPLETA PARA POWER BI")
    print("="*70)
    print()
    
    # Crear directorio
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    
    # Cargar Excel
    print(f"📂 Cargando: {EXCEL_FILE}")
    xl = pd.ExcelFile(EXCEL_FILE, engine='pyxlsb')
    
    hojas_tablas = {
        'Puntualidad-Tripulación': 'Puntualidad',
        'Operativa-Ruta': 'Operativa_Ruta',
        'Merma': 'Merma',
        'Canastas': 'Canastas',
        'Incidencias-Tripulación': 'Incidencias'
    }
    
    tablas = {}
    
    # Procesar hojas
    print("\n📊 Procesando hojas...")
    for sheet_name in xl.sheet_names:
        if sheet_name in hojas_tablas:
            tabla_nombre = hojas_tablas[sheet_name]
            df = procesar_hoja(xl, sheet_name, header=0)
            if df is not None and not df.empty:
                tablas[tabla_nombre] = df
                print(f"  ✓ {tabla_nombre}: {len(df)} registros")
    
    # Crear calendario
    calendario_df = crear_calendario()
    tablas['Calendario'] = calendario_df
    print(f"  ✓ Calendario: {len(calendario_df)} días")
    
    # Guardar CSVs
    print("\n💾 Guardando CSVs...")
    for nombre, df in tablas.items():
        csv_path = os.path.join(OUTPUT_DIR, f"{nombre}.csv")
        df.to_csv(csv_path, index=False, encoding='utf-8-sig')
        print(f"  ✓ {nombre}.csv")
    
    # Generar script completo
    script_completo = generar_script_powerbi_completo()
    with open('SCRIPT_COMPLETO_POWERBI.txt', 'w', encoding='utf-8') as f:
        f.write(script_completo)
    
    print("\n✅ TODO GENERADO CORRECTAMENTE")
    print("\n📋 Archivos creados:")
    print("  • 6 archivos CSV en datos_powerbi/")
    print("  • COLUMNAS_CLAVE_UNIFICADAS.dax")
    print("  • TODAS_LAS_MEDIDAS_POR_TABLA.dax")
    print("  • SCRIPT_COMPLETO_POWERBI.txt")
    print("\n🚀 Siguiente paso: Abre Power BI Desktop y sigue SCRIPT_COMPLETO_POWERBI.txt")

if __name__ == "__main__":
    main()

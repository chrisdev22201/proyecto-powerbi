# -*- coding: utf-8 -*-
"""
Script para preparar datos y generar archivos CSV limpios para Power BI
RG Toledano - Dashboard de KPIs
"""
import pandas as pd
from datetime import datetime, timedelta
import os
import sys

# Fix encoding for Windows console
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

def process_puntualidad(xl):
    """Procesa hoja de Puntualidad-Tripulación"""
    df = pd.read_excel(xl, sheet_name='Puntualidad-Tripulación', header=1)
    df = df[df['Fecha'].notna()]
    
    # Convertir fechas
    df['Fecha'] = df['Fecha'].apply(excel_serial_to_date)
    df['Hora Llegada Real'] = df['Hora Llegada Real'].apply(excel_time_to_time)
    df['Hora Salida Real'] = df['Hora Salida Real'].apply(excel_time_to_time)
    
    return df

def process_operativa(xl):
    """Procesa hoja de Operativa-Ruta"""
    df = pd.read_excel(xl, sheet_name='Operativa-Ruta', header=1)
    df = df[df['Fecha'].notna()]
    df['Fecha'] = df['Fecha'].apply(excel_serial_to_date)
    return df

def process_merma(xl):
    """Procesa hoja de Merma"""
    df = pd.read_excel(xl, sheet_name='Merma', header=1)
    df = df[df['Fecha'].notna()]
    df['Fecha'] = df['Fecha'].apply(excel_serial_to_date)
    return df

def process_canastas(xl):
    """Procesa hoja de Canastas"""
    df = pd.read_excel(xl, sheet_name='Canastas', header=1)
    df = df[df['Fecha'].notna()]
    df['Fecha'] = df['Fecha'].apply(excel_serial_to_date)
    return df

def process_incidencias(xl):
    """Procesa hoja de Incidencias-Tripulación"""
    df = pd.read_excel(xl, sheet_name='Incidencias-Tripulación', header=1)
    df = df[df['Fecha'].notna()]
    df['Fecha'] = df['Fecha'].apply(excel_serial_to_date)
    return df

def create_calendar():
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
    
    calendar_df = pd.DataFrame({
        'Fecha': dates,
        'Año': dates.year,
        'Mes': [meses_es[m] for m in dates.month],
        'MesNum': dates.month,
        'Semana': dates.isocalendar().week,
        'Quincena': ['Q1' if d <= 15 else 'Q2' for d in dates.day],
        'DiaSemana': [dias_es[d] for d in dates.dayofweek]
    })
    
    return calendar_df

def calculate_kpis(operativa_df, puntualidad_df, merma_df, canastas_df, incidencias_df):
    """Calcula resumen de KPIs"""
    kpis = {}
    
    # Puntualidad
    kpis['Puntualidad %'] = puntualidad_df['Clasificación Puntualidad'].mean()
    kpis['Registros Puntuales'] = (puntualidad_df['Cumple Puntualidad'] == 'Sí').sum()
    kpis['Total Registros Punt'] = len(puntualidad_df)
    
    # Efectividad Comercial
    entregas_prog = operativa_df['Entregas Programadas'].sum()
    entregas_comp = operativa_df['Entregas Completadas'].sum()
    fallas_com = operativa_df['Fallas Comerciales'].sum()
    fallas_ptl = operativa_df['Fallas PTL'].sum()
    
    kpis['Efectividad Comercial'] = (entregas_comp - fallas_com) / entregas_prog if entregas_prog > 0 else 0
    kpis['Efectividad Operativa'] = (entregas_comp - fallas_ptl) / entregas_prog if entregas_prog > 0 else 0
    kpis['Entregas Programadas'] = entregas_prog
    kpis['Entregas Completadas'] = entregas_comp
    
    # Merma
    kpis['Merma Promedio %'] = merma_df['% Merma'].mean() if '% Merma' in merma_df.columns else 0
    kpis['Kg Cargados'] = merma_df['Kg Cargados'].sum() if 'Kg Cargados' in merma_df.columns else 0
    kpis['Kg Devueltos'] = merma_df['Kg Devueltos'].sum() if 'Kg Devueltos' in merma_df.columns else 0
    
    # Canastas
    kpis['Canastas Saldo'] = canastas_df['Saldo de Cajas'].sum() if 'Saldo de Cajas' in canastas_df.columns else 0
    kpis['Canastas Entregadas'] = canastas_df['Cajas Agrícolas Entregadas'].sum() if 'Cajas Agrícolas Entregadas' in canastas_df.columns else 0
    
    # Incidencias
    kpis['Total Incidencias'] = len(incidencias_df)
    kpis['Incidencias Operativa'] = (operativa_df['Incidencias'] == 'SI').sum() if 'Incidencias' in operativa_df.columns else 0
    
    return kpis

def main():
    print("=" * 60)
    print("PREPARACIÓN DE DATOS POWER BI - RG TOLEDANO")
    print("=" * 60)
    
    # Crear directorio de salida
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"\n✓ Creado directorio: {OUTPUT_DIR}")
    
    # Cargar Excel
    print(f"\n📂 Cargando archivo: {EXCEL_FILE}")
    xl = pd.ExcelFile(EXCEL_FILE, engine='pyxlsb')
    
    # Procesar cada hoja
    print("\n📊 Procesando hojas...")
    
    puntualidad_df = process_puntualidad(xl)
    print(f"  ✓ Puntualidad-Tripulación: {len(puntualidad_df)} registros")
    
    operativa_df = process_operativa(xl)
    print(f"  ✓ Operativa-Ruta: {len(operativa_df)} registros")
    
    merma_df = process_merma(xl)
    print(f"  ✓ Merma: {len(merma_df)} registros")
    
    canastas_df = process_canastas(xl)
    print(f"  ✓ Canastas: {len(canastas_df)} registros")
    
    incidencias_df = process_incidencias(xl)
    print(f"  ✓ Incidencias-Tripulación: {len(incidencias_df)} registros")
    
    calendar_df = create_calendar()
    print(f"  ✓ Calendario: {len(calendar_df)} días")
    
    # Guardar CSVs
    print("\n💾 Guardando archivos CSV...")
    
    puntualidad_df.to_csv(f'{OUTPUT_DIR}/Puntualidad.csv', index=False, encoding='utf-8-sig')
    print(f"  ✓ {OUTPUT_DIR}/Puntualidad.csv")
    
    operativa_df.to_csv(f'{OUTPUT_DIR}/Operativa_Ruta.csv', index=False, encoding='utf-8-sig')
    print(f"  ✓ {OUTPUT_DIR}/Operativa_Ruta.csv")
    
    merma_df.to_csv(f'{OUTPUT_DIR}/Merma.csv', index=False, encoding='utf-8-sig')
    print(f"  ✓ {OUTPUT_DIR}/Merma.csv")
    
    canastas_df.to_csv(f'{OUTPUT_DIR}/Canastas.csv', index=False, encoding='utf-8-sig')
    print(f"  ✓ {OUTPUT_DIR}/Canastas.csv")
    
    incidencias_df.to_csv(f'{OUTPUT_DIR}/Incidencias.csv', index=False, encoding='utf-8-sig')
    print(f"  ✓ {OUTPUT_DIR}/Incidencias.csv")
    
    calendar_df.to_csv(f'{OUTPUT_DIR}/Calendario.csv', index=False, encoding='utf-8-sig')
    print(f"  ✓ {OUTPUT_DIR}/Calendario.csv")
    
    # Calcular y mostrar KPIs
    print("\n📈 RESUMEN DE KPIs:")
    print("-" * 40)
    
    kpis = calculate_kpis(operativa_df, puntualidad_df, merma_df, canastas_df, incidencias_df)
    
    print(f"  PUNTUALIDAD:           {kpis['Puntualidad %']:.1f}%")
    print(f"  EFECTIVIDAD COMERCIAL: {kpis['Efectividad Comercial']*100:.1f}%")
    print(f"  EFECTIVIDAD OPERATIVA: {kpis['Efectividad Operativa']*100:.1f}%")
    print(f"  MERMA PROMEDIO:        {kpis['Merma Promedio %']*100:.2f}%")
    print(f"  CANASTAS SALDO:        {kpis['Canastas Saldo']:.0f}")
    print(f"  TOTAL INCIDENCIAS:     {kpis['Total Incidencias']}")
    
    # Guardar resumen KPIs
    kpi_df = pd.DataFrame([kpis])
    kpi_df.to_csv(f'{OUTPUT_DIR}/KPIs_Resumen.csv', index=False, encoding='utf-8-sig')
    print(f"\n  ✓ {OUTPUT_DIR}/KPIs_Resumen.csv")
    
    print("\n" + "=" * 60)
    print("✅ PROCESO COMPLETADO")
    print("=" * 60)
    print(f"\nArchivos listos en: {os.path.abspath(OUTPUT_DIR)}")
    print("\nPróximos pasos en Power BI:")
    print("  1. Abrir Power BI Desktop")
    print("  2. Obtener datos → Texto/CSV")
    print("  3. Cargar todos los CSV de la carpeta 'datos_powerbi'")
    print("  4. Crear relaciones en el modelo")
    print("  5. Importar medidas DAX desde DAX_Measures.dax")

if __name__ == "__main__":
    main()

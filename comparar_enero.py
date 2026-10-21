# -*- coding: utf-8 -*-
import pandas as pd

xl = pd.ExcelFile('Matriz_KPIs_Toledano_FINAL ENERO.xlsb', engine='pyxlsb')
df = pd.read_excel(xl, sheet_name='Puntualidad-Tripulación', header=1)

# Filtrar solo registros con fecha valida
df = df[df['Fecha'].notna()]
print(f'Registros con fecha valida: {len(df)}')

# Agrupar por ruta y calcular promedio
resumen = df.groupby('Ruta').agg({
    'Clasificación Puntualidad': 'mean'
}).reset_index()
resumen.columns = ['Ruta', 'Puntualidad Promedio']
print()
print('EXCEL - Puntualidad promedio por Ruta:')
print(resumen.to_string())
print()
prom_global = df['Clasificación Puntualidad'].mean()
print(f'Puntualidad Promedio Global: {prom_global:.2f}%')

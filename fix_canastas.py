# -*- coding: utf-8 -*-
import pandas as pd

xl = pd.ExcelFile('Matriz_KPIs_Toledano_PTL-DRIVE.xlsb', engine='pyxlsb')

# Re-exportar Canastas filtrando filas vacías
print('Re-exportando Canastas...')
df = pd.read_excel(xl, sheet_name='Canastas', header=1)
df = df[df['Ruta'].notna()]  # Filtrar solo filas con Ruta
df.to_csv('datos_powerbi/Canastas.csv', index=False, encoding='utf-8-sig')
print(f'  Guardado: {len(df)} registros con Ruta')
rutas = df['Ruta'].unique().tolist()
print(f'  Rutas: {rutas}')

print()
print('NOTA: Merma no tiene datos por Ruta en el Excel original.')
print('El indicador Merma solo mostrara el promedio global, no por ruta.')

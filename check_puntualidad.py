# -*- coding: utf-8 -*-
import pandas as pd

xl = pd.ExcelFile('Matriz_KPIs_Toledano_PTL-DRIVE.xlsb', engine='pyxlsb')
df = pd.read_excel(xl, sheet_name='Puntualidad-Tripulación', header=1)

print('=== PUNTUALIDAD - Estructura ===')
print('Columnas clave:')
hora = df['Hora Llegada Real'].head(5).tolist()
clasif = df['Clasificación Puntualidad'].head(5).tolist()
print(f'  Hora Llegada Real: {hora}')
print(f'  Clasificación Puntualidad: {clasif}')
print()

# Verificar formato de hora
print('Formato de hora (primeros 10):')
for val in df['Hora Llegada Real'].dropna().head(10):
    print(f'  {val} (tipo: {type(val).__name__})')

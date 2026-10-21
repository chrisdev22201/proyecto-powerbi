# -*- coding: utf-8 -*-
import pandas as pd

xl = pd.ExcelFile('Matriz_KPIs_Toledano_PTL-DRIVE.xlsb', engine='pyxlsb')
df = pd.read_excel(xl, sheet_name='Puntualidad-Tripulación', header=0)

# Convertir fecha Excel serial a fecha legible
df['FechaConv'] = pd.to_datetime('1899-12-30') + pd.to_timedelta(df['Fecha'], unit='D')

# Mostrar registros de una fecha especifica (la mas reciente)
fecha_max = df['Fecha'].max()
fecha_conv = pd.to_datetime('1899-12-30') + pd.to_timedelta(fecha_max, unit='D')
print(f'Fecha mas reciente (serial): {fecha_max}')
print(f'Fecha convertida: {fecha_conv}')
print()

registros = df[df['Fecha'] == fecha_max][['Ruta', 'Hora Llegada Real', 'Clasificación Puntualidad']]
print('Registros del Excel para esa fecha:')
print(registros.to_string())

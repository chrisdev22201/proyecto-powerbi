# -*- coding: utf-8 -*-
"""
Script simple para facilitar la carga en Power BI
Abre el explorador con los archivos y da instrucciones claras
"""
import subprocess
import os

DATA_PATH = r"C:\Users\Chris\Documents\PROYECTO POWERBI\datos_powerbi"

# Abrir explorador en la carpeta de datos
subprocess.Popen(f'explorer "{DATA_PATH}"')

print("""
╔══════════════════════════════════════════════════════════════╗
║           INSTRUCCIONES PARA POWER BI DESKTOP                ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  1. En Power BI que tienes abierto:                         ║
║     Click en "Obtener datos" (en la cinta de opciones)      ║
║                                                              ║
║  2. Selecciona "Texto/CSV"                                  ║
║                                                              ║
║  3. Se abrió el explorador con los archivos CSV.            ║
║     ARRASTRA los archivos uno por uno a Power BI:          ║
║                                                              ║
║     📁 Calendario.csv      (primero este)                   ║
║     📁 Puntualidad.csv                                      ║
║     📁 Operativa_Ruta.csv                                   ║
║     📁 Merma.csv                                            ║
║     📁 Canastas.csv                                         ║
║     📁 Incidencias.csv                                      ║
║                                                              ║
║  4. Para cada archivo, click "Cargar" en la vista previa    ║
║                                                              ║
║  5. Las medidas DAX están en: DAX_Measures.dax              ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
""")

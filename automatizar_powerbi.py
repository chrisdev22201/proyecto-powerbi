# -*- coding: utf-8 -*-
"""
Script mejorado para cargar datos en Power BI Desktop
Usa el portapapeles para mayor confiabilidad
"""
import pyautogui
import pygetwindow as gw
import pyperclip
import time
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

DATA_PATH = r"C:\Users\Chris\Documents\PROYECTO POWERBI\datos_powerbi"

def cargar_csv_power_bi(filepath):
    """Carga un CSV usando el diálogo de Power BI"""
    nombre = os.path.basename(filepath)
    print(f"  Cargando: {nombre}")
    
    # Copiar ruta al portapapeles
    pyperclip.copy(filepath)
    
    # Abrir Get Data con Ctrl+D o Alt+F para archivo
    # En Power BI español: Inicio > Obtener datos > Texto/CSV
    
    # Método: Alt -> H (Inicio) -> G (Obtener datos) -> T (Texto/CSV)
    pyautogui.press('alt')
    time.sleep(0.3)
    pyautogui.press('h')  # Pestaña Inicio
    time.sleep(0.3)
    
    # Buscar "Texto/CSV" en el ribbon
    # Click en Obtener datos
    pyautogui.press('g')  # Obtener datos (debería abrir menú)
    time.sleep(1)
    
    # Escribir para filtrar
    pyautogui.write('texto', interval=0.05)
    time.sleep(0.5)
    pyautogui.press('enter')
    time.sleep(2)
    
    # En el diálogo de abrir archivo, pegar la ruta
    pyautogui.hotkey('ctrl', 'v')  # Pegar ruta del portapapeles
    time.sleep(0.3)
    pyautogui.press('enter')
    time.sleep(3)
    
    # En la vista previa, click en Cargar
    # El botón Cargar suele estar en la parte inferior
    pyautogui.press('tab')
    pyautogui.press('tab')
    pyautogui.press('tab')
    pyautogui.press('enter')
    time.sleep(4)
    
    print(f"  ✓ {nombre}")

def main():
    print("=" * 50)
    print("POWER BI - CARGA AUTOMATICA DE DATOS")
    print("=" * 50)
    
    # Encontrar Power BI
    pbi = None
    for w in gw.getAllWindows():
        if "Power BI" in w.title:
            pbi = w
            break
    
    if not pbi:
        print("ERROR: Power BI no encontrado")
        return
    
    print(f"Ventana: {pbi.title}")
    
    # Activar
    try:
        pbi.restore()
        pbi.activate()
        pbi.maximize()
    except:
        pass
    
    time.sleep(2)
    
    # Archivos a cargar
    archivos = [
        os.path.join(DATA_PATH, "Calendario.csv"),
        os.path.join(DATA_PATH, "Puntualidad.csv"),
        os.path.join(DATA_PATH, "Operativa_Ruta.csv"),
        os.path.join(DATA_PATH, "Merma.csv"),
        os.path.join(DATA_PATH, "Canastas.csv"),
        os.path.join(DATA_PATH, "Incidencias.csv"),
    ]
    
    print("\nIniciando en 3 segundos...")
    print("No toques el mouse ni el teclado.\n")
    time.sleep(3)
    
    for archivo in archivos:
        if os.path.exists(archivo):
            cargar_csv_power_bi(archivo)
        else:
            print(f"  ✗ No existe: {archivo}")
    
    print("\n" + "=" * 50)
    print("COMPLETADO")
    print("=" * 50)
    
    # Screenshot final
    time.sleep(2)
    screenshot = pyautogui.screenshot()
    screenshot.save(os.path.join(DATA_PATH, "..", "powerbi_final.png"))
    print("Screenshot guardado: powerbi_final.png")

if __name__ == "__main__":
    main()

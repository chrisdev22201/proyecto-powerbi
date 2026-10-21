# -*- coding: utf-8 -*-
"""
Script para crear medidas DAX en Power BI Desktop automáticamente
Copia cada medida al portapapeles y simula la creación
"""
import pyautogui
import pygetwindow as gw
import pyperclip
import time
import sys

sys.stdout.reconfigure(encoding='utf-8')
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.3

# Medidas DAX a crear
MEDIDAS = [
    {
        "tabla": "Puntualidad",
        "nombre": "Puntualidad %",
        "formula": "Puntualidad % = AVERAGE(Puntualidad[Clasificación Puntualidad])"
    },
    {
        "tabla": "Operativa_Ruta", 
        "nombre": "Efectividad Comercial",
        "formula": """Efectividad Comercial = 
DIVIDE(
    SUM(Operativa_Ruta[Entregas Completadas]) - SUM(Operativa_Ruta[Fallas Comerciales]),
    SUM(Operativa_Ruta[Entregas Programadas]), 0
)"""
    },
    {
        "tabla": "Operativa_Ruta",
        "nombre": "Efectividad Operativa", 
        "formula": """Efectividad Operativa = 
DIVIDE(
    SUM(Operativa_Ruta[Entregas Completadas]) - SUM(Operativa_Ruta[Fallas PTL]),
    SUM(Operativa_Ruta[Entregas Programadas]), 0
)"""
    },
    {
        "tabla": "Operativa_Ruta",
        "nombre": "Total Incidencias",
        "formula": 'Total Incidencias = COUNTROWS(FILTER(Operativa_Ruta, Operativa_Ruta[Incidencias] = "SI"))'
    },
    {
        "tabla": "Merma",
        "nombre": "Merma Promedio",
        "formula": "Merma Promedio = AVERAGE(Merma[% Merma])"
    },
    {
        "tabla": "Canastas",
        "nombre": "Canastas Saldo",
        "formula": "Canastas Saldo = SUM(Canastas[Saldo de Cajas])"
    }
]

def crear_medida(medida):
    """Crea una medida en Power BI usando atajos de teclado"""
    print(f"  Creando: {medida['nombre']}...")
    
    # Copiar fórmula al portapapeles
    pyperclip.copy(medida['formula'])
    
    # Alt+H para pestaña Inicio, luego buscar Nueva Medida
    # O usar el atajo directo si está configurado
    
    # Abrir campo de nueva medida
    pyautogui.hotkey('alt', 'h')  # Pestaña Inicio
    time.sleep(0.3)
    pyautogui.press('m')  # Nueva medida
    time.sleep(0.5)
    pyautogui.press('m')  # Confirmar nueva medida
    time.sleep(1)
    
    # Ahora debería estar en la barra de fórmulas
    # Pegar la fórmula
    pyautogui.hotkey('ctrl', 'a')  # Seleccionar todo
    time.sleep(0.2)
    pyautogui.hotkey('ctrl', 'v')  # Pegar
    time.sleep(0.3)
    
    # Confirmar con Enter
    pyautogui.press('enter')
    time.sleep(1)
    
    print(f"  ✓ {medida['nombre']}")

def main():
    print("=" * 50)
    print("CREAR MEDIDAS DAX EN POWER BI")
    print("=" * 50)
    
    # Buscar Power BI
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
    
    time.sleep(1)
    
    print("\nCreando 6 medidas DAX...")
    print("No toques el mouse ni teclado.\n")
    time.sleep(2)
    
    for medida in MEDIDAS:
        try:
            crear_medida(medida)
        except Exception as e:
            print(f"  ✗ Error en {medida['nombre']}: {e}")
    
    print("\n" + "=" * 50)
    print("MEDIDAS CREADAS")
    print("=" * 50)
    
    # Screenshot
    time.sleep(1)
    screenshot = pyautogui.screenshot()
    screenshot.save("powerbi_medidas.png")
    print("Screenshot guardado: powerbi_medidas.png")

if __name__ == "__main__":
    main()

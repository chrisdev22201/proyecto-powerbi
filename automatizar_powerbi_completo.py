# -*- coding: utf-8 -*-
"""
Script para automatizar la construcción completa del modelo Power BI
Usa pyautogui para interactuar con Power BI Desktop
"""
import pyautogui
import time
import os
import json
import pyperclip

# Configuración
pyautogui.PAUSE = 2  # Pausa entre acciones
pyautogui.FAILSAFE = True  # Mover mouse a esquina superior izquierda para cancelar

RUTA_DATOS = r"C:\Users\Chris\Documents\PROYECTO POWERBI\datos_powerbi"
ARCHIVOS_CSV = [
    "Calendario.csv",
    "Puntualidad.csv",
    "Operativa_Ruta.csv",
    "Merma.csv",
    "Canastas.csv",
    "Incidencias.csv"
]

def esperar_y_click(imagen, timeout=10, confianza=0.8):
    """Espera a que aparezca una imagen y hace click"""
    try:
        ubicacion = pyautogui.locateOnScreen(imagen, timeout=timeout, confidence=confianza)
        if ubicacion:
            centro = pyautogui.center(ubicacion)
            pyautogui.click(centro)
            return True
    except:
        pass
    return False

def escribir_texto(texto):
    """Escribe texto usando pyperclip para evitar problemas con caracteres especiales"""
    pyperclip.copy(texto)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.5)

def cargar_csv(nombre_archivo):
    """Carga un archivo CSV en Power BI"""
    print(f"\n📂 Cargando {nombre_archivo}...")
    
    # Paso 1: Click en "Obtener datos" o "Get data"
    print("   → Buscando botón 'Obtener datos'...")
    time.sleep(1)
    
    # Intentar diferentes métodos para abrir el diálogo de datos
    try:
        # Método 1: Buscar botón "Obtener datos" en la cinta
        pyautogui.hotkey('alt', 'h')  # Ir a pestaña Inicio
        time.sleep(0.5)
        pyautogui.press('g')  # Letra G para "Get data" / "Obtener datos"
        time.sleep(1)
    except:
        pass
    
    # Paso 2: Seleccionar "Texto/CSV" o "Text/CSV"
    print("   → Seleccionando 'Texto/CSV'...")
    time.sleep(1)
    pyautogui.press('t')  # Letra T para Text/CSV
    time.sleep(1)
    
    # Paso 3: Navegar al archivo
    print(f"   → Navegando a {RUTA_DATOS}...")
    time.sleep(1)
    
    # Pegar la ruta completa
    ruta_completa = os.path.join(RUTA_DATOS, nombre_archivo)
    escribir_texto(ruta_completa)
    time.sleep(1)
    pyautogui.press('enter')
    time.sleep(2)
    
    # Paso 4: Click en "Cargar" o "Load"
    print("   → Haciendo click en 'Cargar'...")
    time.sleep(1)
    pyautogui.press('enter')  # Enter para cargar
    time.sleep(2)
    
    print(f"   ✅ {nombre_archivo} cargado")

def crear_columna_calculada(tabla, nombre_columna, formula):
    """Crea una columna calculada en Power BI"""
    print(f"\n📝 Creando columna '{nombre_columna}' en tabla '{tabla}'...")
    
    # Paso 1: Ir a la vista de datos
    pyautogui.hotkey('ctrl', 'alt', 'd')  # Atajo para vista de datos
    time.sleep(1)
    
    # Paso 2: Seleccionar la tabla
    # Esto requiere buscar la tabla en el panel izquierdo
    # Por ahora, asumimos que el usuario puede hacerlo manualmente
    
    # Paso 3: Click derecho en la tabla → Nueva columna
    # Esto es difícil de automatizar sin conocer la posición exacta
    
    print(f"   ⚠️  Necesitas crear manualmente la columna '{nombre_columna}'")
    print(f"   📋 Fórmula a copiar:")
    print(f"   {formula[:100]}...")

def crear_relacion(tabla_origen, columna_origen, tabla_destino, columna_destino):
    """Crea una relación entre tablas"""
    print(f"\n🔗 Creando relación: {tabla_origen}[{columna_origen}] → {tabla_destino}[{columna_destino}]...")
    
    # Ir a vista de modelo
    pyautogui.hotkey('ctrl', 'alt', 'm')  # Atajo para vista de modelo
    time.sleep(1)
    
    print(f"   ⚠️  Necesitas crear manualmente la relación")
    print(f"   📋 Arrastra {columna_origen} de {tabla_origen} a {columna_destino} de {tabla_destino}")

def main():
    """Función principal"""
    print("="*70)
    print("AUTOMATIZACIÓN POWER BI - MODELO COMPLETO")
    print("="*70)
    print()
    print("⚠️  IMPORTANTE:")
    print("   1. Power BI Desktop debe estar abierto")
    print("   2. Debe estar en español o inglés")
    print("   3. Mueve el mouse a la esquina superior izquierda para CANCELAR")
    print()
    
    respuesta = input("¿Continuar con la automatización? (s/n): ")
    if respuesta.lower() != 's':
        print("Cancelado.")
        return
    
    print("\n⏳ Iniciando en 5 segundos...")
    print("   Mueve el mouse a la esquina superior izquierda para cancelar")
    time.sleep(5)
    
    # Cargar modelo JSON
    try:
        with open('PowerBI_Model_Completo.json', 'r', encoding='utf-8') as f:
            modelo = json.load(f)
    except:
        print("❌ No se encontró PowerBI_Model_Completo.json")
        return
    
    # Paso 1: Cargar todos los CSVs
    print("\n" + "="*70)
    print("PASO 1: CARGAR ARCHIVOS CSV")
    print("="*70)
    
    for archivo in ARCHIVOS_CSV:
        ruta_completa = os.path.join(RUTA_DATOS, archivo)
        if os.path.exists(ruta_completa):
            cargar_csv(archivo)
        else:
            print(f"❌ No se encontró: {ruta_completa}")
    
    print("\n✅ Archivos CSV cargados")
    print("\n⏸️  PAUSA: Verifica que todos los archivos se hayan cargado correctamente")
    input("Presiona Enter para continuar...")
    
    # Paso 2: Crear columnas calculadas
    print("\n" + "="*70)
    print("PASO 2: CREAR COLUMNAS CALCULADAS")
    print("="*70)
    
    columnas = modelo.get('calculatedColumns', [])
    for col in columnas:
        crear_columna_calculada(col['table'], col['name'], col['formula'])
    
    print("\n⏸️  PAUSA: Crea las columnas calculadas usando las fórmulas en COLUMNAS_CLAVE_UNIFICADAS.dax")
    input("Presiona Enter para continuar...")
    
    # Paso 3: Crear relaciones
    print("\n" + "="*70)
    print("PASO 3: CREAR RELACIONES")
    print("="*70)
    
    relaciones = modelo.get('relationships', [])
    for rel in relaciones:
        from_parts = rel['from'].split('.')
        to_parts = rel['to'].split('.')
        crear_relacion(from_parts[0], from_parts[1], to_parts[0], to_parts[1])
    
    print("\n✅ Proceso completado")
    print("\n📋 PRÓXIMOS PASOS:")
    print("   1. Verifica las relaciones en la vista de modelo")
    print("   2. Crea las medidas DAX desde TODAS_LAS_MEDIDAS_POR_TABLA.dax")
    print("   3. Guarda el archivo .pbix")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Cancelado por el usuario")
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

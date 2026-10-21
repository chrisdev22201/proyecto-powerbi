# -*- coding: utf-8 -*-
"""
Script asistente para ayudar con la carga de datos en Power BI
Abre los archivos necesarios y muestra instrucciones claras
"""
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

RUTA_DATOS = r"C:\Users\Chris\Documents\PROYECTO POWERBI\datos_powerbi"
RUTA_PROYECTO = r"C:\Users\Chris\Documents\PROYECTO POWERBI"

def abrir_carpeta_datos():
    """Abre la carpeta con los archivos CSV"""
    print(f"\n📂 Abriendo carpeta de datos: {RUTA_DATOS}")
    subprocess.Popen(f'explorer "{RUTA_DATOS}"')

def abrir_archivo_dax(nombre):
    """Abre un archivo DAX en el editor predeterminado"""
    ruta = os.path.join(RUTA_PROYECTO, nombre)
    if os.path.exists(ruta):
        print(f"\n📝 Abriendo {nombre}...")
        subprocess.Popen(['notepad.exe', ruta])
    else:
        print(f"❌ No se encontró: {nombre}")

def mostrar_instrucciones():
    """Muestra instrucciones paso a paso"""
    print("\n" + "="*70)
    print("🚀 ASISTENTE PARA CONSTRUIR MODELO POWER BI")
    print("="*70)
    print()
    print("✅ Power BI Desktop está ABIERTO")
    print()
    print("📋 SIGUE ESTOS PASOS:")
    print()
    print("1️⃣  CARGAR ARCHIVOS CSV")
    print("   → Se abrió la carpeta con los archivos CSV")
    print("   → En Power BI: Click en 'Obtener datos' → 'Texto/CSV'")
    print("   → Carga estos archivos (en orden):")
    print("      • Calendario.csv (PRIMERO)")
    print("      • Puntualidad.csv")
    print("      • Operativa_Ruta.csv")
    print("      • Merma.csv")
    print("      • Canastas.csv")
    print("      • Incidencias.csv")
    print()
    print("2️⃣  CREAR COLUMNAS CALCULADAS 'Clave'")
    print("   → Se abrirá el archivo COLUMNAS_CLAVE_UNIFICADAS.dax")
    print("   → Copia cada fórmula y créala en su tabla correspondiente")
    print()
    print("3️⃣  CREAR RELACIONES")
    print("   → Ve a Vista de modelo (Ctrl + Alt + M)")
    print("   → Arrastra Fecha de cada tabla hacia Calendario[Fecha]")
    print()
    print("4️⃣  CREAR MEDIDAS DAX")
    print("   → Se abrirá el archivo TODAS_LAS_MEDIDAS_POR_TABLA.dax")
    print("   → Copia las medidas que necesites")
    print()
    print("="*70)
    print()
    print("💡 TIP: Lee el archivo CONSTRUIR_MODELO_COMPLETO.md para más detalles")
    print()

def main():
    """Función principal"""
    print("\n🔧 Preparando asistente...")
    
    # Abrir carpeta de datos
    abrir_carpeta_datos()
    time.sleep(1)
    
    # Abrir archivos DAX
    abrir_archivo_dax("COLUMNAS_CLAVE_UNIFICADAS.dax")
    time.sleep(1)
    abrir_archivo_dax("TODAS_LAS_MEDIDAS_POR_TABLA.dax")
    time.sleep(1)
    abrir_archivo_dax("CONSTRUIR_MODELO_COMPLETO.md")
    
    # Mostrar instrucciones
    mostrar_instrucciones()
    
    print("\n✅ Archivos abiertos. Sigue las instrucciones en pantalla.")
    print("\n⏸️  Presiona Enter cuando hayas cargado los archivos CSV...")
    input()

if __name__ == "__main__":
    import time
    main()

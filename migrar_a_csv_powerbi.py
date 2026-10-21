# -*- coding: utf-8 -*-
"""
Script para ayudar a migrar Power BI de conexión Excel a CSV
Genera instrucciones paso a paso y verifica que los CSV existan
"""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

PROJECT_PATH = r"C:\Users\Chris\Documents\PROYECTO POWERBI"
CSV_PATH = os.path.join(PROJECT_PATH, "datos_powerbi")
PBIX_FILE = os.path.join(PROJECT_PATH, "TOLEDANO3.pbix")

CSV_FILES = [
    "Calendario.csv",
    "Puntualidad.csv",
    "Operativa_Ruta.csv",
    "Merma.csv",
    "Canastas.csv",
    "Incidencias.csv"
]

def verificar_csv():
    """Verifica que todos los CSV existan"""
    print("="*60)
    print("VERIFICACIÓN DE ARCHIVOS CSV")
    print("="*60)
    print()
    
    todos_existen = True
    for csv_file in CSV_FILES:
        ruta_completa = os.path.join(CSV_PATH, csv_file)
        if os.path.exists(ruta_completa):
            tamaño = os.path.getsize(ruta_completa) / 1024  # KB
            print(f"✓ {csv_file} ({tamaño:.1f} KB)")
        else:
            print(f"❌ {csv_file} NO ENCONTRADO")
            todos_existen = False
    
    print()
    return todos_existen

def generar_instrucciones():
    """Genera instrucciones detalladas para migrar"""
    print("="*60)
    print("INSTRUCCIONES PARA MIGRAR A CSV EN POWER BI")
    print("="*60)
    print()
    
    print("PASO 1: Abrir Power Query Editor")
    print("-" * 60)
    print("1. Abre TOLEDANO3.pbix en Power BI Desktop")
    print("2. Ve a la pestaña 'Inicio'")
    print("3. Haz clic en 'Transformar datos' (o 'Editar consultas')")
    print()
    
    print("PASO 2: Eliminar Conexiones a Excel")
    print("-" * 60)
    print("En el panel izquierdo de Power Query Editor:")
    print("1. Identifica las consultas que apuntan a Excel")
    print("   (Busca consultas que mencionen 'Matriz_KPIs_Toledano_PTL-DRIVE.xlsb')")
    print("2. Para cada consulta de Excel:")
    print("   - Click derecho en la consulta")
    print("   - Selecciona 'Eliminar'")
    print("   - Confirma la eliminación")
    print()
    
    print("PASO 3: Crear Nuevas Conexiones a CSV")
    print("-" * 60)
    print("Para cada archivo CSV, sigue estos pasos:")
    print()
    
    for i, csv_file in enumerate(CSV_FILES, 1):
        print(f"{i}. {csv_file}:")
        print(f"   a) Click en 'Nueva fuente' → 'Archivo' → 'Texto/CSV'")
        print(f"   b) Navega a: {CSV_PATH}")
        print(f"   c) Selecciona: {csv_file}")
        print(f"   d) En la vista previa, verifica los datos")
        print(f"   e) Click en 'Cargar' o 'Transformar datos'")
        print()
    
    print("PASO 4: Verificar y Ajustar Tipos de Datos")
    print("-" * 60)
    print("Para cada tabla CSV cargada:")
    print("1. Verifica que la columna 'Fecha' sea tipo 'Fecha'")
    print("2. Si no lo es:")
    print("   - Click derecho en la columna 'Fecha'")
    print("   - Selecciona 'Cambiar tipo' → 'Fecha'")
    print("3. Verifica otros tipos de datos importantes:")
    print("   - Números deben ser 'Número entero' o 'Número decimal'")
    print("   - Textos deben ser 'Texto'")
    print()
    
    print("PASO 5: Renombrar Consultas (Opcional)")
    print("-" * 60)
    print("Si las consultas tienen nombres diferentes, renómbralas:")
    print("- Puntualidad-Tripulación → Puntualidad")
    print("- Operativa-Ruta → Operativa_Ruta")
    print("- Incidencias-Tripulación → Incidencias")
    print("(Click derecho en consulta → Renombrar)")
    print()
    
    print("PASO 6: Cerrar y Aplicar")
    print("-" * 60)
    print("1. Click en 'Cerrar y aplicar' (esquina superior izquierda)")
    print("2. Espera a que se carguen todos los datos")
    print()
    
    print("PASO 7: Verificar Relaciones")
    print("-" * 60)
    print("1. Ve a la 'Vista de modelo' (icono en panel izquierdo)")
    print("2. Verifica que todas las tablas estén conectadas a Calendario")
    print("3. Si falta alguna relación:")
    print("   - Arrastra [Fecha] de la tabla hacia [Fecha] de Calendario")
    print()
    
    print("PASO 8: Guardar")
    print("-" * 60)
    print("1. Archivo → Guardar")
    print("2. ¡Listo! Ahora puedes abrir Excel sin problemas")
    print()

def generar_script_powerquery():
    """Genera código M para cargar CSV directamente"""
    print("="*60)
    print("CÓDIGO POWER QUERY ALTERNATIVO (Opcional)")
    print("="*60)
    print()
    print("Si prefieres usar código M directamente, aquí tienes ejemplos:")
    print()
    
    ejemplo_csv = f'''// Ejemplo para Puntualidad.csv
let
    Source = Csv.Document(File.Contents("{CSV_PATH}\\\\Puntualidad.csv"),[Delimiter=",", Columns=13, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromotedHeaders, {{
        {{"Fecha", type date}},
        {{"Año", Int64.Type}},
        {{"Mes", type text}},
        {{"Semana", Int64.Type}},
        {{"Quincena", type text}},
        {{"Coordinador", type text}},
        {{"Turno", Int64.Type}},
        {{"Ruta", type text}},
        {{"Chofer", type text}},
        {{"Ayudante", type text}},
        {{"Hora Llegada Real", type time}},
        {{"Clasificación Puntualidad", type number}},
        {{"Cumple Puntualidad", type text}}
    }})
in
    ChangedType'''
    
    print(ejemplo_csv)
    print()
    print("Nota: Puedes copiar este código en Power Query Editor →")
    print("      Nueva consulta → Consulta en blanco → Vista avanzada")
    print()

def main():
    print("\n" + "="*60)
    print("MIGRACIÓN DE POWER BI: EXCEL → CSV")
    print("="*60)
    print()
    
    # Verificar que exista el archivo .pbix
    if os.path.exists(PBIX_FILE):
        tamaño = os.path.getsize(PBIX_FILE) / (1024 * 1024)  # MB
        print(f"✓ Archivo Power BI encontrado: TOLEDANO3.pbix ({tamaño:.2f} MB)")
    else:
        print(f"⚠️  Archivo Power BI no encontrado: TOLEDANO3.pbix")
    
    print()
    
    # Verificar CSV
    csv_ok = verificar_csv()
    
    if not csv_ok:
        print("⚠️  ADVERTENCIA: Faltan algunos archivos CSV")
        print("   Ejecuta 'python preparar_datos.py' para generarlos")
        print()
    
    # Generar instrucciones
    generar_instrucciones()
    
    # Generar código alternativo
    generar_script_powerquery()
    
    print("="*60)
    print("MIGRACIÓN COMPLETADA")
    print("="*60)
    print()
    print("Después de migrar, podrás:")
    print("✓ Abrir Excel sin desconectar Power BI")
    print("✓ Trabajar con ambos archivos simultáneamente")
    print("✓ Evitar problemas de bloqueo de archivos")
    print()

if __name__ == "__main__":
    main()

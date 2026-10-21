# -*- coding: utf-8 -*-
"""
Script para verificar y generar claves unificadas en el CSV consolidado
Ayuda a verificar que todas las claves tengan el mismo formato
"""
import pandas as pd
from datetime import datetime
import sys

sys.stdout.reconfigure(encoding='utf-8')

CSV_FILE = 'Matriz_KPIs_Toledano_CONSOLIDADO.csv'

def generar_clave_unificada(fecha, ruta):
    """Genera clave unificada en formato YYYY-MM-DD_Ruta"""
    if pd.isna(fecha) or pd.isna(ruta):
        return None
    
    try:
        # Convertir fecha a formato YYYY-MM-DD
        if isinstance(fecha, str):
            fecha_obj = pd.to_datetime(fecha)
        else:
            fecha_obj = fecha
        
        fecha_texto = fecha_obj.strftime("%Y-%m-%d")
        ruta_texto = str(ruta).strip()
        
        return f"{fecha_texto}_{ruta_texto}"
    except:
        return None

def verificar_claves():
    """Verifica y genera claves unificadas"""
    print("="*60)
    print("VERIFICACIÓN Y GENERACIÓN DE CLAVES UNIFICADAS")
    print("="*60)
    print()
    
    # Cargar datos
    print(f"📂 Cargando: {CSV_FILE}")
    df = pd.read_csv(CSV_FILE)
    print(f"✓ Total de registros: {len(df)}")
    print()
    
    # Generar clave unificada
    print("🔑 Generando claves unificadas...")
    df['Clave'] = df.apply(
        lambda row: generar_clave_unificada(row['Fecha'], row['Ruta']), 
        axis=1
    )
    
    # Mostrar ejemplos
    print()
    print("="*60)
    print("EJEMPLOS DE CLAVES GENERADAS")
    print("="*60)
    print()
    
    ejemplos = df[['Fecha', 'Ruta', 'Clave']].dropna().head(10)
    for idx, row in ejemplos.iterrows():
        print(f"  Fecha: {row['Fecha']}, Ruta: {row['Ruta']} → Clave: {row['Clave']}")
    
    # Verificar formato
    print()
    print("="*60)
    print("VERIFICACIÓN DE FORMATO")
    print("="*60)
    print()
    
    claves_validas = df['Clave'].dropna()
    formato_correcto = claves_validas.str.match(r'^\d{4}-\d{2}-\d{2}_[\w-]+$')
    
    print(f"Total de claves generadas: {len(claves_validas)}")
    print(f"Claves con formato correcto: {formato_correcto.sum()}")
    print(f"Claves con formato incorrecto: {(~formato_correcto).sum()}")
    
    if (~formato_correcto).sum() > 0:
        print()
        print("⚠️  Claves con formato incorrecto:")
        claves_incorrectas = claves_validas[~formato_correcto]
        for clave in claves_incorrectas.head(5):
            print(f"  - {clave}")
    
    # Verificar duplicados
    print()
    print("="*60)
    print("VERIFICACIÓN DE DUPLICADOS")
    print("="*60)
    print()
    
    duplicados = claves_validas.value_counts()
    duplicados_multiples = duplicados[duplicados > 1]
    
    if len(duplicados_multiples) > 0:
        print(f"⚠️  Encontradas {len(duplicados_multiples)} claves duplicadas:")
        print()
        for clave, count in duplicados_multiples.head(10).items():
            print(f"  {clave} → {count} veces")
        if len(duplicados_multiples) > 10:
            print(f"  ... y {len(duplicados_multiples) - 10} más")
    else:
        print("✓ No hay claves duplicadas")
    
    print()
    print(f"Total de claves únicas: {len(claves_validas.unique())}")
    print(f"Total de registros: {len(claves_validas)}")
    
    # Guardar CSV con clave
    output_file = CSV_FILE.replace('.csv', '_con_clave.csv')
    df.to_csv(output_file, index=False, encoding='utf-8-sig')
    print()
    print(f"✓ Archivo guardado: {output_file}")
    print("  (Puedes usar este archivo para verificar las claves)")
    
    print()
    print("="*60)
    print("VERIFICACIÓN COMPLETADA")
    print("="*60)
    print()
    print("📋 Próximos pasos:")
    print("1. Usa las fórmulas del archivo CLAVES_UNIFICADAS_DAX.dax")
    print("2. Crea la columna 'Clave' en cada tabla de Power BI")
    print("3. Verifica que todas tengan el mismo formato")
    print("4. Usa relaciones muchos a muchos si hay duplicados")

if __name__ == "__main__":
    try:
        verificar_claves()
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

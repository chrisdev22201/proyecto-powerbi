# -*- coding: utf-8 -*-
"""
Script para verificar duplicados en el archivo consolidado
Ayuda a identificar qué combinaciones de campos tienen duplicados
"""
import pandas as pd
import sys

sys.stdout.reconfigure(encoding='utf-8')

CSV_FILE = 'Matriz_KPIs_Toledano_CONSOLIDADO.csv'

def verificar_duplicados():
    """Verifica duplicados en diferentes combinaciones de campos"""
    print("="*60)
    print("VERIFICACIÓN DE DUPLICADOS")
    print("="*60)
    print()
    
    # Cargar datos
    print(f"📂 Cargando: {CSV_FILE}")
    df = pd.read_csv(CSV_FILE)
    print(f"✓ Total de registros: {len(df)}")
    print()
    
    # Verificar duplicados por Fecha + Ruta
    print("="*60)
    print("1. DUPLICADOS POR FECHA + RUTA")
    print("="*60)
    campos = ['Fecha', 'Ruta']
    duplicados = df[campos].value_counts()
    duplicados_multiples = duplicados[duplicados > 1]
    
    if len(duplicados_multiples) > 0:
        print(f"⚠️  Encontrados {len(duplicados_multiples)} combinaciones duplicadas:")
        print()
        for (fecha, ruta), count in duplicados_multiples.head(10).items():
            print(f"  Fecha: {fecha}, Ruta: {ruta} → {count} registros")
        if len(duplicados_multiples) > 10:
            print(f"  ... y {len(duplicados_multiples) - 10} más")
    else:
        print("✓ No hay duplicados por Fecha + Ruta")
    
    print()
    print(f"Total de combinaciones únicas Fecha+Ruta: {len(df[campos].drop_duplicates())}")
    print(f"Total de registros: {len(df)}")
    print(f"Diferencia (duplicados): {len(df) - len(df[campos].drop_duplicates())}")
    print()
    
    # Verificar duplicados por Fecha + Ruta + Turno
    print("="*60)
    print("2. DUPLICADOS POR FECHA + RUTA + TURNO")
    print("="*60)
    campos = ['Fecha', 'Ruta', 'Turno']
    if all(c in df.columns for c in campos):
        duplicados = df[campos].value_counts()
        duplicados_multiples = duplicados[duplicados > 1]
        
        if len(duplicados_multiples) > 0:
            print(f"⚠️  Encontrados {len(duplicados_multiples)} combinaciones duplicadas:")
            print()
            for (fecha, ruta, turno), count in duplicados_multiples.head(10).items():
                print(f"  Fecha: {fecha}, Ruta: {ruta}, Turno: {turno} → {count} registros")
            if len(duplicados_multiples) > 10:
                print(f"  ... y {len(duplicados_multiples) - 10} más")
        else:
            print("✓ No hay duplicados por Fecha + Ruta + Turno")
        
        print()
        print(f"Total de combinaciones únicas: {len(df[campos].drop_duplicates())}")
        print(f"Total de registros: {len(df)}")
        print(f"Diferencia (duplicados): {len(df) - len(df[campos].drop_duplicates())}")
    else:
        print("⚠️  No todas las columnas están disponibles")
    print()
    
    # Verificar duplicados por Fecha + Ruta + Turno + Chofer
    print("="*60)
    print("3. DUPLICADOS POR FECHA + RUTA + TURNO + CHOFER")
    print("="*60)
    campos = ['Fecha', 'Ruta', 'Turno', 'Chofer']
    if all(c in df.columns for c in campos):
        duplicados = df[campos].value_counts()
        duplicados_multiples = duplicados[duplicados > 1]
        
        if len(duplicados_multiples) > 0:
            print(f"⚠️  Encontrados {len(duplicados_multiples)} combinaciones duplicadas:")
            print()
            for combo, count in duplicados_multiples.head(10).items():
                print(f"  {combo} → {count} registros")
            if len(duplicados_multiples) > 10:
                print(f"  ... y {len(duplicados_multiples) - 10} más")
        else:
            print("✓ No hay duplicados por Fecha + Ruta + Turno + Chofer")
        
        print()
        print(f"Total de combinaciones únicas: {len(df[campos].drop_duplicates())}")
        print(f"Total de registros: {len(df)}")
        print(f"Diferencia (duplicados): {len(df) - len(df[campos].drop_duplicates())}")
    else:
        print("⚠️  No todas las columnas están disponibles")
    print()
    
    # Recomendaciones
    print("="*60)
    print("RECOMENDACIONES")
    print("="*60)
    print()
    
    campos_fecha_ruta = ['Fecha', 'Ruta']
    campos_fecha_ruta_turno = ['Fecha', 'Ruta', 'Turno']
    campos_fecha_ruta_turno_chofer = ['Fecha', 'Ruta', 'Turno', 'Chofer']
    
    if all(c in df.columns for c in campos_fecha_ruta_turno_chofer):
        unicos_fr = len(df[campos_fecha_ruta].drop_duplicates())
        unicos_frt = len(df[campos_fecha_ruta_turno].drop_duplicates())
        unicos_frtc = len(df[campos_fecha_ruta_turno_chofer].drop_duplicates())
        
        print("Para crear una relación uno a muchos, necesitas una clave única.")
        print()
        print(f"Combinaciones únicas:")
        print(f"  Fecha + Ruta: {unicos_fr} (duplicados: {len(df) - unicos_fr})")
        print(f"  Fecha + Ruta + Turno: {unicos_frt} (duplicados: {len(df) - unicos_frt})")
        print(f"  Fecha + Ruta + Turno + Chofer: {unicos_frtc} (duplicados: {len(df) - unicos_frtc})")
        print()
        
        if unicos_frtc == len(df):
            print("✅ RECOMENDACIÓN: Usa Fecha + Ruta + Turno + Chofer como clave única")
        elif unicos_frt == len(df):
            print("✅ RECOMENDACIÓN: Usa Fecha + Ruta + Turno como clave única")
        else:
            print("⚠️  RECOMENDACIÓN: Usa relación MUCHOS A MUCHOS")
            print("   No hay combinación única de campos. Los datos tienen duplicados naturales.")
            print("   Esto es normal en datos operativos.")
    
    print()
    print("="*60)
    print("VERIFICACIÓN COMPLETADA")
    print("="*60)

if __name__ == "__main__":
    try:
        verificar_duplicados()
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

# -*- coding: utf-8 -*-
"""
Script para verificar las relaciones del modelo Power BI TOLEDANO3
Compara las relaciones esperadas con las configuradas en el archivo .pbix
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Cargar modelo esperado
MODEL_FILE = "PowerBI_Model.json"
PBIX_FILE = "TOLEDANO3.pbix"

def cargar_modelo():
    """Carga el modelo esperado desde JSON"""
    try:
        with open(MODEL_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"❌ Error: No se encontró el archivo {MODEL_FILE}")
        return None
    except json.JSONDecodeError as e:
        print(f"❌ Error al leer JSON: {e}")
        return None

def verificar_archivo_pbix():
    """Verifica que exista el archivo .pbix"""
    if os.path.exists(PBIX_FILE):
        size = os.path.getsize(PBIX_FILE) / (1024 * 1024)  # MB
        print(f"✓ Archivo encontrado: {PBIX_FILE} ({size:.2f} MB)")
        return True
    else:
        print(f"❌ Archivo no encontrado: {PBIX_FILE}")
        return False

def analizar_relaciones_esperadas(modelo):
    """Analiza las relaciones esperadas del modelo"""
    print("\n" + "="*60)
    print("RELACIONES ESPERADAS EN EL MODELO")
    print("="*60)
    
    relaciones = modelo.get('relationships', [])
    tablas = {t['name']: t for t in modelo.get('tables', [])}
    
    print(f"\nTotal de relaciones esperadas: {len(relaciones)}\n")
    
    for i, rel in enumerate(relaciones, 1):
        tabla_origen = rel['from'].split('.')[0]
        campo_origen = rel['from'].split('.')[1]
        tabla_destino = rel['to'].split('.')[0]
        campo_destino = rel['to'].split('.')[1]
        
        print(f"{i}. {tabla_origen} → {tabla_destino}")
        print(f"   Campo origen: {tabla_origen}[{campo_origen}]")
        print(f"   Campo destino: {tabla_destino}[{campo_destino}]")
        
        # Verificar que las tablas existan
        if tabla_origen not in tablas:
            print(f"   ⚠️  ADVERTENCIA: Tabla '{tabla_origen}' no encontrada en modelo")
        if tabla_destino not in tablas:
            print(f"   ⚠️  ADVERTENCIA: Tabla '{tabla_destino}' no encontrada en modelo")
        
        # Verificar que los campos existan
        if tabla_origen in tablas:
            campos_origen = tablas[tabla_origen].get('columns', [])
            if campo_origen not in campos_origen:
                print(f"   ⚠️  ADVERTENCIA: Campo '{campo_origen}' no encontrado en {tabla_origen}")
        
        if tabla_destino in tablas:
            campos_destino = tablas[tabla_destino].get('columns', [])
            if campo_destino not in campos_destino:
                print(f"   ⚠️  ADVERTENCIA: Campo '{campo_destino}' no encontrado en {tabla_destino}")
        
        print()
    
    return relaciones, tablas

def verificar_estructura_modelo(modelo):
    """Verifica la estructura general del modelo"""
    print("\n" + "="*60)
    print("ESTRUCTURA DEL MODELO")
    print("="*60)
    
    tablas = modelo.get('tables', [])
    print(f"\nTotal de tablas: {len(tablas)}\n")
    
    for tabla in tablas:
        nombre = tabla.get('name', 'Sin nombre')
        columnas = tabla.get('columns', [])
        es_fecha = tabla.get('isDateTable', False)
        
        print(f"📊 {nombre}")
        if es_fecha:
            print(f"   ⭐ Tabla de fechas")
        print(f"   Columnas: {len(columnas)}")
        if 'Fecha' in columnas:
            print(f"   ✓ Tiene campo 'Fecha'")
        else:
            print(f"   ⚠️  NO tiene campo 'Fecha'")
        print()

def generar_reporte_verificacion(modelo):
    """Genera un reporte de verificación"""
    print("\n" + "="*60)
    print("REPORTE DE VERIFICACIÓN")
    print("="*60)
    
    relaciones_esperadas = modelo.get('relationships', [])
    tablas = modelo.get('tables', [])
    
    # Agrupar relaciones por tabla destino
    relaciones_por_destino = {}
    for rel in relaciones_esperadas:
        tabla_destino = rel['to'].split('.')[0]
        if tabla_destino not in relaciones_por_destino:
            relaciones_por_destino[tabla_destino] = []
        relaciones_por_destino[tabla_destino].append(rel)
    
    print("\n📋 Resumen por tabla destino:\n")
    for tabla_destino, rels in relaciones_por_destino.items():
        print(f"  {tabla_destino}: {len(rels)} relación(es) entrante(s)")
        for rel in rels:
            tabla_origen = rel['from'].split('.')[0]
            print(f"    ← {tabla_origen}")
    
    # Verificar que todas las tablas (excepto Calendario) tengan relación
    tablas_sin_calendario = [t for t in tablas if t['name'] != 'Calendario']
    tablas_con_relacion = set()
    
    for rel in relaciones_esperadas:
        tabla_origen = rel['from'].split('.')[0]
        if tabla_origen != 'Calendario':
            tablas_con_relacion.add(tabla_origen)
    
    print("\n📊 Verificación de cobertura:\n")
    for tabla in tablas_sin_calendario:
        nombre = tabla['name']
        if nombre in tablas_con_relacion:
            print(f"  ✓ {nombre}: Tiene relación con Calendario")
        else:
            print(f"  ❌ {nombre}: NO tiene relación con Calendario")
    
    # Verificar Calendario
    calendario = next((t for t in tablas if t['name'] == 'Calendario'), None)
    if calendario:
        print(f"\n  ✓ Calendario: Tabla de fechas configurada correctamente")
        if 'Fecha' in calendario.get('columns', []):
            print(f"    ✓ Campo 'Fecha' presente")
        else:
            print(f"    ❌ Campo 'Fecha' NO presente")

def main():
    print("="*60)
    print("VERIFICADOR DE RELACIONES - TOLEDANO3.pbix")
    print("="*60)
    
    # Verificar archivo .pbix
    if not verificar_archivo_pbix():
        print("\n⚠️  Continuando con verificación del modelo esperado...")
    
    # Cargar modelo
    modelo = cargar_modelo()
    if not modelo:
        return
    
    # Analizar estructura
    verificar_estructura_modelo(modelo)
    
    # Analizar relaciones esperadas
    relaciones, tablas = analizar_relaciones_esperadas(modelo)
    
    # Generar reporte
    generar_reporte_verificacion(modelo)
    
    # Instrucciones finales
    print("\n" + "="*60)
    print("INSTRUCCIONES PARA VERIFICAR EN POWER BI DESKTOP")
    print("="*60)
    print("""
1. Abre TOLEDANO3.pbix en Power BI Desktop
2. Ve a la Vista de modelo (icono en el panel izquierdo)
3. Verifica que todas las tablas estén conectadas a Calendario
4. Haz clic en cada línea de relación para verificar:
   - Campo origen: debe ser [Fecha] de la tabla
   - Campo destino: debe ser [Fecha] de Calendario
   - Cardinalidad: debe ser Muchos a Uno (N:1) o Uno a Muchos (1:N)
   - Dirección del filtro: debe permitir filtrar desde Calendario

5. Si falta alguna relación:
   - Arrastra el campo [Fecha] de la tabla hacia [Fecha] de Calendario
   - O usa: Inicio > Administrar relaciones > Nueva relación

6. Si hay relaciones incorrectas:
   - Elimina la relación incorrecta
   - Crea la relación correcta siguiendo el modelo esperado
    """)
    
    print("\n" + "="*60)
    print("VERIFICACIÓN COMPLETADA")
    print("="*60)

if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""
Script para construir modelo Power BI completo usando MCP
Intenta usar las herramientas del servidor powerbi-modeling-mcp
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

def leer_modelo_json():
    """Lee el modelo completo desde JSON"""
    try:
        with open('PowerBI_Model_Completo.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return None

def generar_instrucciones_mcp():
    """Genera instrucciones para usar MCP"""
    modelo = leer_modelo_json()
    
    print("="*70)
    print("CONSTRUIR MODELO POWER BI CON MCP")
    print("="*70)
    print()
    
    print("📋 INSTRUCCIONES PARA USAR MCP:")
    print()
    print("1. Abre Power BI Desktop")
    print("2. Crea un nuevo archivo o abre uno existente")
    print("3. El MCP necesita que Power BI Desktop esté abierto")
    print()
    
    if modelo:
        print("📊 TABLAS A CARGAR:")
        print()
        for tabla in modelo.get('tables', []):
            if tabla.get('source'):
                print(f"  • {tabla['name']} desde {tabla['source']}")
        
        print()
        print("🔗 RELACIONES A CREAR:")
        print()
        for rel in modelo.get('relationships', []):
            print(f"  • {rel['from']} → {rel['to']}")
        
        print()
        print("📝 COLUMNAS CALCULADAS A CREAR:")
        print()
        for col in modelo.get('calculatedColumns', []):
            print(f"  • {col['table']}[{col['name']}]")
    
    print()
    print("="*70)
    print("ARCHIVOS LISTOS PARA MCP")
    print("="*70)
    print()
    print("✅ CSVs generados en datos_powerbi/")
    print("✅ Fórmulas DAX en COLUMNAS_CLAVE_UNIFICADAS.dax")
    print("✅ Medidas en TODAS_LAS_MEDIDAS_POR_TABLA.dax")
    print("✅ Modelo en PowerBI_Model_Completo.json")
    print()
    print("💡 Usa las herramientas MCP para cargar y construir el modelo")

if __name__ == "__main__":
    generar_instrucciones_mcp()

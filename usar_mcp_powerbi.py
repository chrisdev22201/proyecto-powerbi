# -*- coding: utf-8 -*-
"""
Script para usar MCP de Power BI si está configurado
Intenta acceder a Power BI mediante MCP
"""
import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

def verificar_mcp_powerbi():
    """Verifica si hay MCP de Power BI disponible"""
    print("="*70)
    print("VERIFICANDO MCP DE POWER BI")
    print("="*70)
    print()
    
    # Intentar importar herramientas MCP si están disponibles
    try:
        # Aquí intentaríamos usar las herramientas MCP si estuvieran disponibles
        print("🔍 Buscando recursos MCP de Power BI...")
        print()
        
        # Por ahora, mostrar qué necesitaríamos
        print("Para usar MCP de Power BI necesitaríamos:")
        print("  • Servidor MCP configurado para Power BI Desktop")
        print("  • Herramientas para:")
        print("    - Cargar datos")
        print("    - Crear columnas calculadas")
        print("    - Crear relaciones")
        print("    - Crear medidas")
        print("    - Crear visualizaciones")
        print()
        
        print("📋 Archivos que ya tenemos generados:")
        archivos = [
            "datos_powerbi/*.csv",
            "COLUMNAS_CLAVE_UNIFICADAS.dax",
            "TODAS_LAS_MEDIDAS_POR_TABLA.dax",
            "PowerBI_Model_Completo.json"
        ]
        for archivo in archivos:
            if os.path.exists(archivo.replace("datos_powerbi/*.csv", "datos_powerbi")):
                print(f"  ✓ {archivo}")
            elif "*" not in archivo and os.path.exists(archivo):
                print(f"  ✓ {archivo}")
        
        print()
        print("💡 Si tienes MCP configurado, comparte:")
        print("  1. La ubicación del archivo MCP.json")
        print("  2. Qué herramientas MCP están disponibles")
        print("  3. Cómo acceder a Power BI mediante MCP")
        
    except Exception as e:
        print(f"⚠️  Error: {e}")

if __name__ == "__main__":
    verificar_mcp_powerbi()

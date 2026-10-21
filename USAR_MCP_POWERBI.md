# Usar MCP de Power BI Modeling

## ✅ MCP Configurado

Tu servidor MCP está configurado en:
- **Servidor:** `powerbi-modeling-mcp`
- **Ubicación:** `C:\Users\Chris\.vscode\extensions\analysis-services.powerbi-modeling-mcp-0.1.9-win32-x64\server\powerbi-modeling-mcp.exe`

## 🚀 Cómo Usar el MCP

El servidor MCP de Power BI Modeling generalmente proporciona herramientas para:

1. **Cargar datos** en tablas
2. **Crear columnas calculadas**
3. **Crear relaciones** entre tablas
4. **Crear medidas DAX**
5. **Crear visualizaciones**

## 📋 Pasos para Construir el Modelo Completo

### Paso 1: Abrir Power BI Desktop

1. Abre Power BI Desktop
2. Crea un nuevo archivo o abre uno existente
3. El MCP necesita que Power BI Desktop esté abierto para funcionar

### Paso 2: Cargar Datos mediante MCP

Usa las herramientas MCP para cargar los CSVs:

**Archivos a cargar:**
- `datos_powerbi/Calendario.csv`
- `datos_powerbi/Puntualidad.csv`
- `datos_powerbi/Operativa_Ruta.csv`
- `datos_powerbi/Merma.csv`
- `datos_powerbi/Canastas.csv`
- `datos_powerbi/Incidencias.csv`

### Paso 3: Crear Columnas Calculadas Clave

Para cada tabla (Puntualidad, Operativa_Ruta, Merma, Canastas, Incidencias):

Usa el MCP para crear la columna calculada `Clave` con la fórmula del archivo `COLUMNAS_CLAVE_UNIFICADAS.dax`

### Paso 4: Crear Relaciones

Usa el MCP para crear relaciones:
- `Puntualidad[Fecha]` → `Calendario[Fecha]`
- `Operativa_Ruta[Fecha]` → `Calendario[Fecha]`
- `Merma[Fecha]` → `Calendario[Fecha]`
- `Canastas[Fecha]` → `Calendario[Fecha]`
- `Incidencias[Fecha]` → `Calendario[Fecha]`

### Paso 5: Crear Medidas DAX

Usa el MCP para crear las medidas del archivo `TODAS_LAS_MEDIDAS_POR_TABLA.dax`

## 💡 Nota

Si el MCP no está respondiendo, puede ser que:
1. Power BI Desktop necesita estar abierto
2. Necesitas tener un archivo .pbix abierto
3. El servidor MCP necesita reiniciarse

## 📁 Archivos Listos

Todos los archivos están generados y listos:
- ✅ 6 CSVs en `datos_powerbi/`
- ✅ Fórmulas DAX en `COLUMNAS_CLAVE_UNIFICADAS.dax`
- ✅ Medidas en `TODAS_LAS_MEDIDAS_POR_TABLA.dax`
- ✅ Modelo JSON en `PowerBI_Model_Completo.json`

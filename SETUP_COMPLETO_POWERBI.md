# Setup Completo de Power BI - Desde Excel

## 🎯 Objetivo

Crear un modelo completo de Power BI desde el archivo Excel `Matriz_KPIs_Toledano_PTL-DRIVE.xlsb`

## ✅ Archivos Generados Automáticamente

El script `crear_powerbi_completo.py` ha generado:

### 📊 Archivos CSV (en carpeta `datos_powerbi/`)
- ✅ `Calendario.csv` - 731 días (2024-2025)
- ✅ `Puntualidad.csv` - 252 registros
- ✅ `Operativa_Ruta.csv` - 150 registros
- ✅ `Merma.csv` - 105 registros
- ✅ `Canastas.csv` - 46 registros
- ✅ `Incidencias.csv` - 1 registro

### 📋 Archivos de Configuración
- ✅ `PowerBI_Model_Completo.json` - Modelo completo con relaciones
- ✅ `PowerQuery_Completo.pq` - Script Power Query M
- ✅ `COLUMNAS_CLAVE_UNIFICADAS.dax` - Fórmulas para columnas Clave
- ✅ `TODAS_LAS_MEDIDAS_POR_TABLA.dax` - Todas las medidas DAX

## 🚀 Pasos para Crear Power BI Completo

### Paso 1: Cargar Datos en Power BI Desktop

1. **Abre Power BI Desktop**
2. **Obtener datos** → **Texto/CSV**
3. Navega a: `C:\Users\Chris\Documents\PROYECTO POWERBI\datos_powerbi`
4. Carga estos archivos **en este orden**:
   - `Calendario.csv` (primero)
   - `Puntualidad.csv`
   - `Operativa_Ruta.csv`
   - `Merma.csv`
   - `Canastas.csv`
   - `Incidencias.csv`

5. Para cada archivo:
   - Verifica la vista previa
   - Asegúrate que la columna `Fecha` sea tipo **Fecha**
   - Click en **Cargar**

### Paso 2: Crear Columnas Calculadas "Clave"

Para cada tabla (excepto Calendario):

1. **Selecciona la tabla** en el panel de campos
2. **Click derecho** en el nombre de la tabla → **Nueva columna**
3. **Nombre:** `Clave`
4. **Fórmula:** Copia la fórmula correspondiente del archivo `COLUMNAS_CLAVE_UNIFICADAS.dax`

**Tablas que necesitan Clave:**
- Puntualidad
- Operativa_Ruta
- Merma
- Canastas
- Incidencias

**Fórmula estándar (cambia solo el nombre de la tabla):**

```dax
Clave = 
VAR FechaTexto = IF(
    ISBLANK('NombreTabla'[Fecha]), 
    "", 
    FORMAT('NombreTabla'[Fecha], "YYYY-MM-DD")
)
VAR RutaTexto = IF(
    ISBLANK('NombreTabla'[Ruta]), 
    "", 
    TRIM('NombreTabla'[Ruta])
)
RETURN
IF(
    FechaTexto = "" || RutaTexto = "",
    BLANK(),
    FechaTexto & "_" & RutaTexto
)
```

### Paso 3: Crear Relaciones

1. Ve a **Vista de modelo** (icono en panel izquierdo)
2. **Relaciones con Calendario:**
   - Arrastra `Puntualidad[Fecha]` → `Calendario[Fecha]`
   - Arrastra `Operativa_Ruta[Fecha]` → `Calendario[Fecha]`
   - Arrastra `Merma[Fecha]` → `Calendario[Fecha]`
   - Arrastra `Canastas[Fecha]` → `Calendario[Fecha]`
   - Arrastra `Incidencias[Fecha]` → `Calendario[Fecha]`

3. **Configurar Calendario como tabla de fechas:**
   - Click derecho en tabla `Calendario` → **Marcar como tabla de fechas**
   - Selecciona columna `Fecha`

4. **Relaciones entre tablas (opcional, muchos a muchos):**
   - Si necesitas relacionar tablas entre sí, usa las columnas `Clave`
   - Arrastra `Tabla1[Clave]` → `Tabla2[Clave]`
   - Configura como **Muchos a muchos**

### Paso 4: Crear Medidas DAX

Para cada medida:

1. **Selecciona la tabla** donde va la medida
2. **Click derecho** → **Nueva medida**
3. **Copia y pega** la fórmula del archivo `TODAS_LAS_MEDIDAS_POR_TABLA.dax`

**Medidas principales por tabla:**

#### Tabla: Puntualidad
- `Puntualidad %`
- `Registros Puntuales`
- `Tasa Cumplimiento Puntualidad`

#### Tabla: Operativa_Ruta
- `Efectividad Comercial`
- `Efectividad Operativa`
- `Total Entregas Programadas`
- `Total Entregas Completadas`
- `% Puntualidad Salida`

#### Tabla: Merma
- `Merma Promedio %`
- `Total Kg Cargados`
- `Total Kg Devueltos`

#### Tabla: Canastas
- `Canastas Saldo Total`
- `Canastas Entregadas`
- `Canastas Devueltas`

#### Tabla: Incidencias
- `Total Incidencias Detalle`
- `Incidencias Graves`

### Paso 5: Guardar y Verificar

1. **Archivo** → **Guardar como**
2. Nombre: `TOLEDANO_COMPLETO.pbix`
3. **Verifica el modelo:**
   - Vista de modelo → Todas las tablas relacionadas con Calendario
   - Panel de campos → Todas las medidas creadas
   - Vista de datos → Columnas Clave con formato correcto

## 📊 Estructura Final del Modelo

```
Calendario (Tabla de fechas)
    ↑
    ├── Puntualidad (por Fecha)
    ├── Operativa_Ruta (por Fecha)
    ├── Merma (por Fecha)
    ├── Canastas (por Fecha)
    └── Incidencias (por Fecha)

Relaciones adicionales (opcional):
    Puntualidad[Clave] ↔ Operativa_Ruta[Clave] (muchos a muchos)
    Operativa_Ruta[Clave] ↔ Merma[Clave] (muchos a muchos)
    Operativa_Ruta[Clave] ↔ Canastas[Clave] (muchos a muchos)
```

## 🔄 Actualizar Datos

Cuando actualices el Excel:

1. Ejecuta: `python crear_powerbi_completo.py`
2. En Power BI: **Inicio** → **Actualizar**
3. O: **Transformar datos** → Click derecho en cada tabla → **Actualizar**

## 📁 Archivos de Referencia

- `crear_powerbi_completo.py` - Script principal (ya ejecutado)
- `COLUMNAS_CLAVE_UNIFICADAS.dax` - Fórmulas de columnas Clave
- `TODAS_LAS_MEDIDAS_POR_TABLA.dax` - Todas las medidas DAX
- `PowerBI_Model_Completo.json` - Modelo completo en JSON
- `PowerQuery_Completo.pq` - Script Power Query M

## ✅ Checklist Final

- [ ] CSV generados correctamente
- [ ] Datos cargados en Power BI
- [ ] Columnas Clave creadas en todas las tablas
- [ ] Relaciones con Calendario creadas
- [ ] Calendario marcado como tabla de fechas
- [ ] Medidas DAX creadas
- [ ] Modelo guardado
- [ ] Visualizaciones creadas

## 🎨 Próximos Pasos

1. Crear visualizaciones usando las medidas
2. Crear dashboard con KPIs principales
3. Configurar filtros por fecha, ruta, coordinador
4. Agregar gráficos comparativos

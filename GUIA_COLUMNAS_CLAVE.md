# Guía: Columnas Calculadas Clave Unificadas

## 🎯 Objetivo

Crear columnas calculadas "Clave" idénticas en todas las tablas con el formato:
- **Formato:** `YYYY-MM-DD_Ruta`
- **Ejemplo:** `2021-12-08_3007-1`

## 📋 Formato Estándar

Todas las columnas Clave usarán exactamente la misma fórmula, solo cambiando el nombre de la tabla:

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

## 🔧 Pasos para Crear/Actualizar Columnas Clave

### Paso 1: Identificar Tablas

Las tablas que necesitan la columna Clave son:
- ✅ Canastas
- ✅ Operativa_Ruta
- ✅ Merma
- ✅ Puntualidad
- ✅ Incidencias
- ✅ Datos_Consolidados (si usas el CSV consolidado)

### Paso 2: Crear/Actualizar Columna en Cada Tabla

Para cada tabla:

1. **Selecciona la tabla** en el panel de campos (lado derecho)
2. **Click derecho** en el nombre de la tabla → **Nueva columna**
3. **Nombre:** `Clave` (exactamente así, sin espacios ni caracteres especiales)
4. **Fórmula:** Copia la fórmula correspondiente del archivo `COLUMNAS_CLAVE_UNIFICADAS.dax`
5. **Confirma** con Enter o click en ✓

### Paso 3: Eliminar Columnas Clave Antiguas

Si ya tienes columnas como:
- `Clave2`
- `Clave_Canastas`
- `Clave_Operativa`
- Cualquier otra variación

**Elimínalas:**
1. Click derecho en la columna antigua → **Eliminar**
2. Confirma la eliminación

### Paso 4: Verificar Formato

Crea una tabla visual temporal para verificar:

1. Arrastra la columna `Clave` de cada tabla a una tabla visual
2. Verifica que todas tengan el mismo formato: `2021-12-08_3007-1`
3. Ejemplos correctos:
   - ✅ `2021-12-08_3007-1`
   - ✅ `2021-12-15_3009-1`
   - ✅ `2021-12-17_8008-1`
4. Ejemplos incorrectos (si ves estos, hay un error):
   - ❌ `_3007-1` (falta fecha)
   - ❌ `2021/12/08_3007-1` (formato de fecha diferente)
   - ❌ `2021-12-08_ 3007-1` (espacios extra)

## 📊 Fórmulas por Tabla

### Tabla: Canastas

```dax
Clave = 
VAR FechaTexto = IF(
    ISBLANK('Canastas'[Fecha]), 
    "", 
    FORMAT('Canastas'[Fecha], "YYYY-MM-DD")
)
VAR RutaTexto = IF(
    ISBLANK('Canastas'[Ruta]), 
    "", 
    TRIM('Canastas'[Ruta])
)
RETURN
IF(
    FechaTexto = "" || RutaTexto = "",
    BLANK(),
    FechaTexto & "_" & RutaTexto
)
```

### Tabla: Operativa_Ruta

```dax
Clave = 
VAR FechaTexto = IF(
    ISBLANK('Operativa_Ruta'[Fecha]), 
    "", 
    FORMAT('Operativa_Ruta'[Fecha], "YYYY-MM-DD")
)
VAR RutaTexto = IF(
    ISBLANK('Operativa_Ruta'[Ruta]), 
    "", 
    TRIM('Operativa_Ruta'[Ruta])
)
RETURN
IF(
    FechaTexto = "" || RutaTexto = "",
    BLANK(),
    FechaTexto & "_" & RutaTexto
)
```

### Tabla: Merma

```dax
Clave = 
VAR FechaTexto = IF(
    ISBLANK('Merma'[Fecha]), 
    "", 
    FORMAT('Merma'[Fecha], "YYYY-MM-DD")
)
VAR RutaTexto = IF(
    ISBLANK('Merma'[Ruta]), 
    "", 
    TRIM('Merma'[Ruta])
)
RETURN
IF(
    FechaTexto = "" || RutaTexto = "",
    BLANK(),
    FechaTexto & "_" & RutaTexto
)
```

### Tabla: Puntualidad

```dax
Clave = 
VAR FechaTexto = IF(
    ISBLANK('Puntualidad'[Fecha]), 
    "", 
    FORMAT('Puntualidad'[Fecha], "YYYY-MM-DD")
)
VAR RutaTexto = IF(
    ISBLANK('Puntualidad'[Ruta]), 
    "", 
    TRIM('Puntualidad'[Ruta])
)
RETURN
IF(
    FechaTexto = "" || RutaTexto = "",
    BLANK(),
    FechaTexto & "_" & RutaTexto
)
```

### Tabla: Incidencias

```dax
Clave = 
VAR FechaTexto = IF(
    ISBLANK('Incidencias'[Fecha]), 
    "", 
    FORMAT('Incidencias'[Fecha], "YYYY-MM-DD")
)
VAR RutaTexto = IF(
    ISBLANK('Incidencias'[Ruta]), 
    "", 
    TRIM('Incidencias'[Ruta])
)
RETURN
IF(
    FechaTexto = "" || RutaTexto = "",
    BLANK(),
    FechaTexto & "_" & RutaTexto
)
```

## ⚠️ Diferencias Importantes

### ❌ COLUMNA CALCULADA (lo que necesitas)
- Se crea con: **Nueva columna**
- Aparece en cada fila de la tabla
- Se puede usar en relaciones
- Se puede usar en filtros

### ✅ MEDIDA (NO es lo que necesitas)
- Se crea con: **Nueva medida**
- Se calcula dinámicamente según contexto
- NO se puede usar en relaciones
- Solo se muestra en visualizaciones

## ✅ Checklist

- [ ] Crear columna `Clave` en tabla Canastas
- [ ] Crear columna `Clave` en tabla Operativa_Ruta
- [ ] Crear columna `Clave` en tabla Merma
- [ ] Crear columna `Clave` en tabla Puntualidad
- [ ] Crear columna `Clave` en tabla Incidencias
- [ ] Eliminar columnas clave antiguas (Clave2, Clave_Canastas, etc.)
- [ ] Verificar formato en tabla visual
- [ ] Todas las claves tienen formato `YYYY-MM-DD_Ruta`

## 🔍 Verificación Rápida

Después de crear todas las columnas, verifica:

1. **Mismo formato:** Todas las claves deben verse igual: `2021-12-08_3007-1`
2. **Sin espacios extra:** No debe haber espacios antes o después del guion bajo
3. **Fechas consistentes:** Todas en formato `YYYY-MM-DD`
4. **Rutas limpias:** Sin espacios adicionales (gracias a TRIM)

## 📁 Archivos

- `COLUMNAS_CLAVE_UNIFICADAS.dax`: Todas las fórmulas listas para copiar
- `GUIA_COLUMNAS_CLAVE.md`: Esta guía

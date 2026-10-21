# Pasos para Unificar Todas las Columnas Clave

## 🔴 Problema Detectado

En tu modelo Power BI tienes:
- `Clave1` en Bitacora-Operativa
- `Clave2` en Merma
- `Clave3` en Operativa-Ruta
- `Clave4` en Puntualidad-Tripulación
- `Clave5` en Canastas
- `ClaveFechaRuta` en DimFechaRuta

Y además, el formato de `Clave5` es diferente: `2026-12-15_01/01/8053` en lugar de `2021-12-08_3007-1`

## ✅ Solución: Unificar Todas las Claves

### Paso 1: Crear Nueva Columna "Clave" en Cada Tabla

Para cada tabla, crea una nueva columna llamada **"Clave"** (sin número):

#### Tabla: Bitacora-Operativa
1. Selecciona la tabla **Bitacora-Operativa**
2. Click derecho → **Nueva columna**
3. Nombre: `Clave`
4. Fórmula:
```dax
Clave = 
VAR FechaTexto = IF(
    ISBLANK('Bitacora-Operativa'[Fecha]), 
    "", 
    FORMAT('Bitacora-Operativa'[Fecha], "YYYY-MM-DD")
)
VAR RutaTexto = IF(
    ISBLANK('Bitacora-Operativa'[Ruta]), 
    "", 
    TRIM('Bitacora-Operativa'[Ruta])
)
RETURN
IF(
    FechaTexto = "" || RutaTexto = "",
    BLANK(),
    FechaTexto & "_" & RutaTexto
)
```

#### Tabla: Canastas
1. Selecciona la tabla **Canastas**
2. Click derecho → **Nueva columna**
3. Nombre: `Clave`
4. Fórmula:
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

#### Tabla: DimFechaRuta
1. Selecciona la tabla **DimFechaRuta**
2. Click derecho → **Nueva columna**
3. Nombre: `Clave`
4. Fórmula:
```dax
Clave = 
VAR FechaTexto = IF(
    ISBLANK('DimFechaRuta'[Fecha]), 
    "", 
    FORMAT('DimFechaRuta'[Fecha], "YYYY-MM-DD")
)
VAR RutaTexto = IF(
    ISBLANK('DimFechaRuta'[Ruta]), 
    "", 
    TRIM('DimFechaRuta'[Ruta])
)
RETURN
IF(
    FechaTexto = "" || RutaTexto = "",
    BLANK(),
    FechaTexto & "_" & RutaTexto
)
```

#### Tabla: Merma
1. Selecciona la tabla **Merma**
2. Click derecho → **Nueva columna**
3. Nombre: `Clave`
4. Fórmula:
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

#### Tabla: Operativa-Ruta
1. Selecciona la tabla **Operativa-Ruta**
2. Click derecho → **Nueva columna**
3. Nombre: `Clave`
4. Fórmula:
```dax
Clave = 
VAR FechaTexto = IF(
    ISBLANK('Operativa-Ruta'[Fecha]), 
    "", 
    FORMAT('Operativa-Ruta'[Fecha], "YYYY-MM-DD")
)
VAR RutaTexto = IF(
    ISBLANK('Operativa-Ruta'[Ruta]), 
    "", 
    TRIM('Operativa-Ruta'[Ruta])
)
RETURN
IF(
    FechaTexto = "" || RutaTexto = "",
    BLANK(),
    FechaTexto & "_" & RutaTexto
)
```

#### Tabla: Puntualidad-Tripulación
1. Selecciona la tabla **Puntualidad-Tripulación**
2. Click derecho → **Nueva columna**
3. Nombre: `Clave`
4. Fórmula:
```dax
Clave = 
VAR FechaTexto = IF(
    ISBLANK('Puntualidad-Tripulación'[Fecha]), 
    "", 
    FORMAT('Puntualidad-Tripulación'[Fecha], "YYYY-MM-DD")
)
VAR RutaTexto = IF(
    ISBLANK('Puntualidad-Tripulación'[Ruta]), 
    "", 
    TRIM('Puntualidad-Tripulación'[Ruta])
)
RETURN
IF(
    FechaTexto = "" || RutaTexto = "",
    BLANK(),
    FechaTexto & "_" & RutaTexto
)
```

### Paso 2: Actualizar Relaciones

1. **Elimina las relaciones antiguas** que usan Clave1, Clave2, Clave3, Clave4, Clave5
2. **Crea nuevas relaciones** usando la columna `Clave` unificada:
   - Vista de modelo → Arrastra `Tabla1[Clave]` hacia `Tabla2[Clave]`
   - Configura como **Muchos a muchos**

### Paso 3: Eliminar Columnas Antiguas

Después de crear las nuevas columnas `Clave` y actualizar las relaciones:

1. **Elimina Clave1** de Bitacora-Operativa
2. **Elimina Clave2** de Merma
3. **Elimina Clave3** de Operativa-Ruta
4. **Elimina Clave4** de Puntualidad-Tripulación
5. **Elimina Clave5** de Canastas
6. **Elimina ClaveFechaRuta** de DimFechaRuta (o renómbrala a `Clave`)

**Cómo eliminar:**
- Click derecho en la columna → **Eliminar**
- Confirma la eliminación

### Paso 4: Verificar Formato

Crea una tabla visual temporal:
1. Arrastra `Clave` de cada tabla
2. Verifica que todas tengan formato: `YYYY-MM-DD_Ruta`
3. Ejemplos correctos:
   - ✅ `2021-12-08_3007-1`
   - ✅ `2021-12-15_3009-1`
   - ✅ `2026-12-30_8053-1`

## 📋 Formato Esperado

Todas las claves deben verse así:
- `YYYY-MM-DD_Ruta`
- Ejemplo: `2021-12-08_3007-1`

**NO debe verse así:**
- ❌ `2026-12-15_01/01/8053` (formato incorrecto con fechas en la ruta)
- ❌ `_3007-1` (falta fecha)
- ❌ `2021/12/08_3007-1` (formato de fecha diferente)

## ✅ Checklist Final

- [ ] Crear columna `Clave` en Bitacora-Operativa
- [ ] Crear columna `Clave` en Canastas
- [ ] Crear columna `Clave` en DimFechaRuta
- [ ] Crear columna `Clave` en Merma
- [ ] Crear columna `Clave` en Operativa-Ruta
- [ ] Crear columna `Clave` en Puntualidad-Tripulación
- [ ] Actualizar relaciones para usar `Clave`
- [ ] Eliminar Clave1, Clave2, Clave3, Clave4, Clave5, ClaveFechaRuta
- [ ] Verificar que todas las claves tengan el mismo formato

## 📁 Archivos

- `UNIFICAR_TODAS_LAS_CLAVES.dax`: Todas las fórmulas listas para copiar
- `PASOS_UNIFICAR_CLAVES.md`: Esta guía

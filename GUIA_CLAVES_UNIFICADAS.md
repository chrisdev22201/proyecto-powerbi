# Guía: Unificar Columnas Clave en Power BI

## 🎯 Objetivo

Crear columnas calculadas "Clave" con el mismo formato en todas las tablas:
- **Formato:** `YYYY-MM-DD_Ruta`
- **Ejemplo:** `2021-12-08_3007-1`

## 📋 Formato Estándar

```
Fecha (YYYY-MM-DD) + "_" + Ruta
```

**Características:**
- Fecha siempre en formato `YYYY-MM-DD` (ej: 2021-12-08)
- Separador: guion bajo `_`
- Ruta sin espacios adicionales (usando TRIM)
- Maneja valores en blanco correctamente

## 🔧 Pasos para Aplicar

### Paso 1: Identificar Tablas con Columnas Clave

En Power BI Desktop:
1. Ve a **Vista de modelo**
2. Identifica todas las tablas que tienen una columna "Clave" o "Clave2"
3. Anota los nombres de las tablas

### Paso 2: Crear/Actualizar Columna Clave en Cada Tabla

Para cada tabla (Canastas, Operativa_Ruta, Merma, Puntualidad, Incidencias):

1. **Selecciona la tabla** en el panel de campos
2. **Click derecho** → **Nueva columna**
3. **Nombre:** `Clave`
4. **Fórmula:** Copia la fórmula correspondiente del archivo `CLAVES_UNIFICADAS_DAX.dax`

**Ejemplo para tabla Canastas:**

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

### Paso 3: Eliminar Columnas Clave Antiguas

1. Si tienes columnas como "Clave2", "Clave_Canastas", etc.:
   - Click derecho en la columna → **Eliminar**
   - Confirma la eliminación

### Paso 4: Verificar Formato

Crea una tabla visual temporal para verificar:

1. Arrastra la columna `Clave` de cada tabla a una tabla visual
2. Verifica que todas tengan el mismo formato: `YYYY-MM-DD_Ruta`
3. Ejemplos esperados:
   - ✅ `2021-12-08_3007-1`
   - ✅ `2021-12-15_3009-1`
   - ❌ `_3007-1` (incorrecto, falta fecha)
   - ❌ `2021/12/08_3007-1` (incorrecto, formato de fecha diferente)

## 📊 Ejemplos de Valores Correctos

| Fecha | Ruta | Clave Resultante |
|-------|------|------------------|
| 2021-12-08 | 3007-1 | `2021-12-08_3007-1` |
| 2021-12-15 | 3009-1 | `2021-12-15_3009-1` |
| 2021-12-17 | 8008-1 | `2021-12-17_8008-1` |
| (en blanco) | 3007-1 | `BLANK()` |
| 2021-12-08 | (en blanco) | `BLANK()` |

## ⚠️ Notas Importantes

1. **Valores en blanco:** Si Fecha o Ruta están en blanco, la clave será `BLANK()` (no generará valores como "_3007-1")

2. **Espacios:** La fórmula usa `TRIM()` para eliminar espacios adicionales en Ruta

3. **Formato de fecha:** Siempre usa `YYYY-MM-DD` para consistencia

4. **Duplicados:** Recuerda que estas claves pueden tener duplicados (es normal). Para relaciones, usa **muchos a muchos**

## 🔗 Usar Claves para Relaciones

Después de crear las claves unificadas:

1. **Relación muchos a muchos:**
   - Arrastra `Tabla1[Clave]` hacia `Tabla2[Clave]`
   - Configura como **muchos a muchos**

2. **O usar medidas DAX:**
   ```dax
   // Ejemplo: Sumar canastas relacionadas
   Canastas Relacionadas = 
   CALCULATE(
       SUM('Canastas'[Saldo de Cajas]),
       'Canastas'[Clave] = SELECTEDVALUE('Operativa_Ruta'[Clave])
   )
   ```

## 📁 Archivos Creados

- `CLAVES_UNIFICADAS_DAX.dax`: Fórmulas listas para copiar en cada tabla
- `GUIA_CLAVES_UNIFICADAS.md`: Esta guía

## ✅ Checklist

- [ ] Crear columna `Clave` en tabla Canastas
- [ ] Crear columna `Clave` en tabla Operativa_Ruta
- [ ] Crear columna `Clave` en tabla Merma
- [ ] Crear columna `Clave` en tabla Puntualidad
- [ ] Crear columna `Clave` en tabla Incidencias
- [ ] Eliminar columnas clave antiguas (Clave2, Clave_Canastas, etc.)
- [ ] Verificar formato en tabla visual
- [ ] Crear relaciones usando las claves (muchos a muchos)

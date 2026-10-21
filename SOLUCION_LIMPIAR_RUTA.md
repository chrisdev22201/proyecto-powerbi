# Solución: Eliminar "01/01/" de las Claves

## 🔴 Problema

Las claves tienen formato: `2026-12-15_01/01/8053`
Y quieres que quede: `2026-12-15_8053-1` (o `2026-12-15_8053`)

## ✅ Solución

La fórmula extrae solo la parte después de la última barra "/" en la ruta.

### Fórmula para Canastas (y todas las demás tablas)

```dax
Clave = 
VAR FechaTexto = IF(
    ISBLANK('Canastas'[Fecha]), 
    "", 
    FORMAT('Canastas'[Fecha], "YYYY-MM-DD")
)
VAR RutaCompleta = IF(
    ISBLANK('Canastas'[Ruta]), 
    "", 
    TRIM('Canastas'[Ruta])
)
VAR RutaLimpia = 
    IF(
        RutaCompleta = "",
        "",
        // Extraer solo después de la última barra "/"
        VAR PosicionUltimaBarra = SEARCH("/", RutaCompleta, 1, 0, SEARCH_MODE_BACKWARD)
        RETURN
        IF(
            PosicionUltimaBarra > 0,
            RIGHT(RutaCompleta, LEN(RutaCompleta) - PosicionUltimaBarra),
            RutaCompleta
        )
    )
RETURN
IF(
    FechaTexto = "" || RutaLimpia = "",
    BLANK(),
    FechaTexto & "_" & RutaLimpia
)
```

## 🔧 Cómo Aplicar

1. **Selecciona la tabla** (ej: Canastas)
2. **Click derecho** en la columna `Clave` → **Editar columna**
3. **Reemplaza la fórmula** con la nueva fórmula de arriba
4. **Confirma** con Enter

## 📊 Ejemplos de Transformación

| Ruta Original | Ruta Limpia | Clave Final |
|---------------|-------------|-------------|
| `01/01/8053` | `8053` | `2026-12-15_8053` |
| `01/01/3007-1` | `3007-1` | `2026-12-15_3007-1` |
| `3007-1` | `3007-1` | `2026-12-15_3007-1` |
| `8053` | `8053` | `2026-12-15_8053` |

## ⚠️ Nota sobre SEARCH_MODE_BACKWARD

Si tu versión de Power BI no soporta `SEARCH_MODE_BACKWARD`, usa esta versión alternativa:

```dax
Clave = 
VAR FechaTexto = IF(
    ISBLANK('Canastas'[Fecha]), 
    "", 
    FORMAT('Canastas'[Fecha], "YYYY-MM-DD")
)
VAR RutaCompleta = IF(
    ISBLANK('Canastas'[Ruta]), 
    "", 
    TRIM('Canastas'[Ruta])
)
VAR RutaLimpia = 
    IF(
        RutaCompleta = "",
        "",
        // Si contiene "/", extraer solo después de la última "/"
        IF(
            CONTAINSSTRING(RutaCompleta, "/"),
            RIGHT(
                RutaCompleta,
                LEN(RutaCompleta) - 
                FIND("|", SUBSTITUTE(RutaCompleta, "/", "|", LEN(RutaCompleta) - LEN(SUBSTITUTE(RutaCompleta, "/", ""))))
            ),
            RutaCompleta
        )
    )
RETURN
IF(
    FechaTexto = "" || RutaLimpia = "",
    BLANK(),
    FechaTexto & "_" & RutaLimpia
)
```

## 📋 Pasos Rápidos

1. **Edita la columna Clave** en cada tabla
2. **Reemplaza la fórmula** con la nueva (que limpia la ruta)
3. **Verifica** que las claves queden sin "01/01/"

## 📁 Archivos

- `CLAVES_LIMPIAS_SIN_FECHA_EN_RUTA.dax`: Todas las fórmulas corregidas
- `SOLUCION_LIMPIAR_RUTA.md`: Esta guía

# Solución: Error de Conversión de Hora en DAX

## 🔴 Problema

Error al ejecutar la medida:
```
No se puede convertir el valor "6:30:00 a. m." del tipo Text al tipo Number.
```

La columna `Hora Salida Real` contiene texto en formato "HH:MM" (ej: "06:30"), y `VALUE()` no puede convertir texto de hora directamente.

## ✅ Solución

### Opción 1: Medida DAX Corregida (Recomendada)

Usa esta medida en lugar de la original:

```dax
% Puntualidad Salida = 
VAR HoraTexto = TRIM([Hora Salida Real])
RETURN
IF(
    ISBLANK(HoraTexto) || HoraTexto = "",
    BLANK(),
    VAR PosicionDosPuntos = SEARCH(":", HoraTexto, 1, BLANK())
    VAR Hora = VALUE(LEFT(HoraTexto, PosicionDosPuntos - 1))
    VAR Minuto = VALUE(MID(HoraTexto, PosicionDosPuntos + 1, 2))
    VAR HoraDecimal = (Hora + Minuto/60) / 24
    RETURN
    DIVIDE(
        IF(
            HoraDecimal <= 0.229167, 100,  // 5:30 AM o antes = 100%
            IF(HoraDecimal <= 0.25, 90, 10)  // 6:00 AM o antes = 90%, después = 10%
        ),
        100
    )
)
```

### Opción 2: Crear Columna Calculada (Alternativa)

Si prefieres tener una columna numérica, crea una columna calculada:

1. En la tabla `Operativa_Ruta`, click derecho → **Nueva columna**
2. Nombre: `Hora Salida Decimal`
3. Fórmula:

```dax
Hora Salida Decimal = 
VAR HoraTexto = TRIM([Hora Salida Real])
RETURN
IF(
    ISBLANK(HoraTexto) || HoraTexto = "",
    BLANK(),
    VAR PosicionDosPuntos = SEARCH(":", HoraTexto, 1, BLANK())
    VAR Hora = VALUE(LEFT(HoraTexto, PosicionDosPuntos - 1))
    VAR Minuto = VALUE(MID(HoraTexto, PosicionDosPuntos + 1, 2))
    RETURN
    (Hora + Minuto/60) / 24
)
```

Luego usa esta columna en tu medida:

```dax
% Puntualidad Salida = 
VAR Hora = [Hora Salida Decimal]
RETURN
IF(
    ISBLANK(Hora),
    BLANK(),
    DIVIDE(
        IF(
            Hora <= 0.229167, 100,
            IF(Hora <= 0.25, 90, 10)
        ),
        100
    )
)
```

## 📊 Explicación de los Valores

- **0.229167** = 5:30 AM (5.5 horas ÷ 24)
- **0.25** = 6:00 AM (6 horas ÷ 24)

## 🔧 Pasos para Aplicar

1. Abre Power BI Desktop
2. Ve a la tabla `Operativa_Ruta`
3. Click derecho → **Nueva medida**
4. Nombre: `% Puntualidad Salida`
5. Copia y pega la medida corregida (Opción 1)
6. Confirma con Enter

## ⚠️ Notas Importantes

- La medida maneja valores en blanco correctamente
- Funciona con formato "HH:MM" (ej: "06:30", "5:30")
- Si tienes formato "HH:MM:SS", la medida también funcionará (solo usa horas y minutos)
- Si tienes formato con "a. m." o "p. m.", necesitarás ajustar la medida

## 🎯 Si Tienes Formato con AM/PM

Si tus horas tienen formato "6:30:00 a. m.", usa esta versión:

```dax
% Puntualidad Salida = 
VAR HoraTexto = TRIM([Hora Salida Real])
RETURN
IF(
    ISBLANK(HoraTexto) || HoraTexto = "",
    BLANK(),
    VAR TextoSinAMPM = SUBSTITUTE(SUBSTITUTE(HoraTexto, " a. m.", ""), " p. m.", "")
    VAR PosicionDosPuntos = SEARCH(":", TextoSinAMPM, 1, BLANK())
    VAR Hora = VALUE(LEFT(TextoSinAMPM, PosicionDosPuntos - 1))
    VAR Minuto = VALUE(MID(TextoSinAMPM, PosicionDosPuntos + 1, 2))
    VAR EsPM = CONTAINSSTRING(HoraTexto, "p. m.") || CONTAINSSTRING(HoraTexto, "PM")
    VAR Hora24 = IF(EsPM && Hora < 12, Hora + 12, IF(NOT(EsPM) && Hora = 12, 0, Hora))
    VAR HoraDecimal = (Hora24 + Minuto/60) / 24
    RETURN
    DIVIDE(
        IF(
            HoraDecimal <= 0.229167, 100,
            IF(HoraDecimal <= 0.25, 90, 10)
        ),
        100
    )
)
```

## 📁 Archivos Creados

- `MEDIDAS_PUNTUALIDAD_DAX.dax`: Todas las medidas corregidas
- `SOLUCION_PUNTUALIDAD.md`: Esta guía

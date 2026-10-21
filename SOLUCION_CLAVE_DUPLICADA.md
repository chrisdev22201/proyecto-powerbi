# Solución: Error de Clave Duplicada en Relaciones Power BI

## 🔴 Problema

Error al crear relación:
```
La columna '' de la tabla '' contiene un valor duplicado '_3007-1' 
y esto no se permite para las columnas del lado uno de una relación 
de varios a uno ni para las columnas que se usan como clave principal.
```

## ❌ Fórmula Incorrecta

```dax
Clave2 = IF(ISBLANK('Canastas'[Fecha]), "", 'Canastas'[Fecha]) & "_" & 
         IF(ISBLANK('Canastas'[Ruta]), "", FORMAT(YEAR('Canastas'[Ruta]), "0000") & "-1")
```

**Problemas:**
1. `YEAR('Canastas'[Ruta])` no funciona porque `Ruta` es texto, no fecha
2. Genera valores duplicados cuando `Fecha` está en blanco
3. La combinación Fecha + Ruta puede tener duplicados en los datos

## ✅ Solución 1: Clave Corregida (Solo si necesitas relación uno a muchos)

Si realmente necesitas una relación uno a muchos, primero debes eliminar duplicados o agregar más campos a la clave:

```dax
Clave2 = 
VAR FechaTexto = IF(ISBLANK('Canastas'[Fecha]), "", FORMAT('Canastas'[Fecha], "YYYY-MM-DD"))
VAR RutaTexto = IF(ISBLANK('Canastas'[Ruta]), "", 'Canastas'[Ruta])
VAR TurnoTexto = IF(ISBLANK('Canastas'[Turno]), "", FORMAT('Canastas'[Turno], "0"))
RETURN
FechaTexto & "_" & RutaTexto & "_" & TurnoTexto
```

**Nota:** Esto solo funcionará si la combinación Fecha + Ruta + Turno es única.

## ✅ Solución 2: Relación Muchos a Muchos (Recomendada)

Si tienes múltiples registros con la misma Fecha y Ruta, usa una relación **muchos a muchos**:

1. **Elimina la columna calculada Clave2** (no la necesitas)
2. Crea la relación directamente usando **Fecha** y **Ruta**:
   - En Vista de modelo, arrastra `Canastas[Fecha]` hacia la otra tabla `[Fecha]`
   - Luego arrastra `Canastas[Ruta]` hacia la otra tabla `[Ruta]`
   - Power BI creará automáticamente una relación compuesta

3. O crea la relación manualmente:
   - Click derecho en la relación → **Editar relación**
   - Selecciona ambas tablas
   - Selecciona **Fecha** y **Ruta** en ambas tablas
   - Cardinalidad: **Muchos a muchos**

## ✅ Solución 3: Usar Solo Fecha (Más Simple)

Si solo necesitas relacionar por fecha (como en el modelo original):

1. **Elimina la columna Clave2**
2. Crea relación simple: `Canastas[Fecha]` → `Calendario[Fecha]` (o la otra tabla)
3. Usa medidas DAX para filtrar por Ruta cuando sea necesario

## ✅ Solución 4: Verificar y Limpiar Duplicados

Si necesitas la clave única, primero verifica duplicados:

```dax
// Medida para contar duplicados
Duplicados Clave = 
VAR Clave = IF(ISBLANK('Canastas'[Fecha]), "", FORMAT('Canastas'[Fecha], "YYYY-MM-DD")) & "_" & 
            IF(ISBLANK('Canastas'[Ruta]), "", 'Canastas'[Ruta])
RETURN
COUNTROWS(
    FILTER(
        ALL('Canastas'),
        (IF(ISBLANK('Canastas'[Fecha]), "", FORMAT('Canastas'[Fecha], "YYYY-MM-DD")) & "_" & 
         IF(ISBLANK('Canastas'[Ruta]), "", 'Canastas'[Ruta])) = Clave
    )
)
```

Luego filtra o elimina duplicados en Power Query antes de crear la relación.

## 🎯 Recomendación Final

**Para tu modelo actual, usa la Solución 3:**
- Relaciona todas las tablas con `Calendario` por `Fecha` (como está en el modelo original)
- No necesitas claves compuestas
- Usa medidas DAX para filtrar por Ruta cuando sea necesario

Ejemplo de medida que filtra por Ruta:

```dax
Canastas por Ruta = 
CALCULATE(
    SUM('Canastas'[Saldo de Cajas]),
    'Canastas'[Ruta] = SELECTEDVALUE('Operativa_Ruta'[Ruta])
)
```

## 📋 Pasos para Corregir

1. **Elimina la columna Clave2** de la tabla Canastas
2. **Elimina cualquier relación** que uses Clave2
3. **Crea relación simple**: `Canastas[Fecha]` → `Calendario[Fecha]`
4. Si necesitas relacionar con otra tabla por Fecha + Ruta:
   - Usa relación muchos a muchos
   - O crea medidas DAX que filtren por ambos campos

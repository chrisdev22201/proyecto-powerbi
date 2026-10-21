# Solución: Duplicados en Relaciones Power BI

## 🔴 Problema

Error al crear relación:
```
La columna contiene un valor duplicado '_01/01/3007_' 
y esto no se permite para las columnas del lado uno de una relación.
```

## 📊 Causa del Problema

Los datos tienen **múltiples registros con la misma combinación de Fecha + Ruta**. Esto es normal en datos operativos donde:
- Una ruta puede tener múltiples entregas en el mismo día
- Puede haber múltiples turnos
- Puede haber múltiples registros por diferentes métricas

## ✅ Solución 1: Relación Muchos a Muchos (Recomendada)

**No uses una columna calculada como clave única.** En su lugar:

1. **Elimina todas las columnas calculadas de clave** (Clave2, Clave_Canastas, etc.)

2. **Crea relación compuesta directamente:**
   - Ve a **Vista de modelo**
   - Arrastra `Tabla1[Fecha]` hacia `Tabla2[Fecha]`
   - Arrastra `Tabla1[Ruta]` hacia `Tabla2[Ruta]`
   - Power BI creará automáticamente una relación compuesta

3. **Configura la relación:**
   - Click derecho en la relación → **Propiedades**
   - Cardinalidad: **Muchos a muchos**
   - Dirección del filtro cruzado: **Ambos** o **Unidireccional**

## ✅ Solución 2: Agregar Campo Adicional a la Clave

Si realmente necesitas una relación uno a muchos, agrega más campos para hacer la clave única:

```dax
Clave_Unica = 
VAR FechaTexto = IF(ISBLANK('Canastas'[Fecha]), "", FORMAT('Canastas'[Fecha], "YYYY-MM-DD"))
VAR RutaTexto = IF(ISBLANK('Canastas'[Ruta]), "", 'Canastas'[Ruta])
VAR TurnoTexto = IF(ISBLANK('Canastas'[Turno]), "", FORMAT('Canastas'[Turno], "0"))
VAR ChoferTexto = IF(ISBLANK('Canastas'[Chofer]), "", 'Canastas'[Chofer])
RETURN
FechaTexto & "_" & RutaTexto & "_" & TurnoTexto & "_" & ChoferTexto
```

**Verifica que sea única:**

```dax
// Medida para verificar duplicados
Duplicados = 
VAR ClaveActual = 'Canastas'[Clave_Unica]
RETURN
COUNTROWS(
    FILTER(
        ALL('Canastas'),
        'Canastas'[Clave_Unica] = ClaveActual
    )
)
```

Si esta medida muestra valores > 1, aún hay duplicados.

## ✅ Solución 3: Eliminar Duplicados en Power Query

Antes de crear la relación, elimina duplicados:

1. **Transformar datos** → Power Query Editor
2. Selecciona la tabla con duplicados
3. Selecciona las columnas que definen la unicidad (Fecha, Ruta, Turno)
4. Click derecho → **Eliminar duplicados**
5. **Cerrar y aplicar**

## ✅ Solución 4: Usar Solo Fecha (Más Simple)

Si no necesitas relacionar por Ruta específicamente:

1. **Elimina todas las columnas de clave compuesta**
2. **Crea relación simple:** `Tabla1[Fecha]` → `Tabla2[Fecha]`
3. **Usa medidas DAX para filtrar por Ruta:**

```dax
// Ejemplo: Sumar canastas filtradas por ruta
Canastas por Ruta = 
CALCULATE(
    SUM('Canastas'[Saldo de Cajas]),
    'Canastas'[Ruta] = SELECTEDVALUE('Operativa_Ruta'[Ruta])
)
```

## 🎯 Recomendación para tu Modelo

**Usa la Solución 1 (Muchos a Muchos):**

1. Todas las tablas relacionadas con `Calendario` por `Fecha` (como está ahora)
2. Si necesitas relacionar tablas entre sí por Fecha + Ruta:
   - Usa relación **muchos a muchos**
   - No necesitas columnas calculadas
   - Power BI manejará los duplicados automáticamente

## 📋 Pasos Inmediatos

1. **Elimina la columna Clave2** (o cualquier columna de clave que hayas creado)
2. **Elimina cualquier relación** que use esa columna
3. **Crea relación muchos a muchos:**
   - Vista de modelo
   - Arrastra Fecha y Ruta entre las tablas
   - Configura como muchos a muchos

## ⚠️ Importante

**No intentes forzar una relación uno a muchos si los datos tienen duplicados.** Esto causará errores y resultados incorrectos. Es mejor usar:
- Relación muchos a muchos
- O medidas DAX que filtren por los campos necesarios

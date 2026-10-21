# 🚀 CONSTRUIR MODELO POWER BI COMPLETO

## ✅ Power BI Desktop está ABIERTO

Perfecto, ahora vamos a construir el modelo completo paso a paso.

---

## 📋 PASO 1: CARGAR ARCHIVOS CSV (5 minutos)

### 1.1. Cargar Calendario.csv (PRIMERO)

1. En Power BI Desktop, click en **"Obtener datos"** (botón grande en la cinta)
2. Selecciona **"Texto/CSV"**
3. Navega a: `C:\Users\Chris\Documents\PROYECTO POWERBI\datos_powerbi`
4. Selecciona **`Calendario.csv`**
5. Click en **"Cargar"** (no "Transformar datos")

### 1.2. Cargar los demás archivos

Repite el proceso para cada archivo (en este orden):

- ✅ `Calendario.csv` (ya cargado)
- 📁 `Puntualidad.csv`
- 📁 `Operativa_Ruta.csv`
- 📁 `Merma.csv`
- 📁 `Canastas.csv`
- 📁 `Incidencias.csv`

**💡 Tip:** Puedes cargar múltiples archivos a la vez:
- Click en "Obtener datos" → "Texto/CSV"
- Mantén presionado **Ctrl** y selecciona todos los archivos
- Click en "Abrir"
- Para cada archivo en la lista, click en "Cargar"

---

## 📝 PASO 2: CREAR COLUMNAS CALCULADAS "Clave" (10 minutos)

Necesitas crear una columna calculada `Clave` en cada tabla (excepto Calendario).

### 2.1. Tabla Puntualidad

1. En el panel izquierdo, click derecho en **"Puntualidad"**
2. Selecciona **"Nueva columna"**
3. En la barra de fórmulas, borra todo y pega esta fórmula:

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

4. Presiona **Enter** para confirmar

### 2.2. Tabla Operativa_Ruta

1. Click derecho en **"Operativa_Ruta"** → **"Nueva columna"**
2. Pega esta fórmula:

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

### 2.3. Tabla Merma

1. Click derecho en **"Merma"** → **"Nueva columna"**
2. Pega esta fórmula:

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

### 2.4. Tabla Canastas

1. Click derecho en **"Canastas"** → **"Nueva columna"**
2. Pega esta fórmula:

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

### 2.5. Tabla Incidencias

1. Click derecho en **"Incidencias"** → **"Nueva columna"**
2. Pega esta fórmula:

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

**💡 Tip:** Todas las fórmulas están en el archivo `COLUMNAS_CLAVE_UNIFICADAS.dax` - puedes copiar desde ahí.

---

## 🔗 PASO 3: CREAR RELACIONES (3 minutos)

1. Ve a la **Vista de modelo** (icono de diagrama en el panel izquierdo, o **Ctrl + Alt + M**)

2. Arrastra y conecta las siguientes relaciones:

   - **Puntualidad[Fecha]** → **Calendario[Fecha]**
   - **Operativa_Ruta[Fecha]** → **Calendario[Fecha]**
   - **Merma[Fecha]** → **Calendario[Fecha]**
   - **Canastas[Fecha]** → **Calendario[Fecha]**
   - **Incidencias[Fecha]** → **Calendario[Fecha]**

3. Para cada relación:
   - Arrastra el campo **Fecha** de la tabla origen
   - Suéltalo sobre el campo **Fecha** de la tabla **Calendario**
   - Verifica que la relación sea **Muchos a uno** (Many to One)
   - Click en **"Aceptar"**

**💡 Tip:** Power BI debería detectar automáticamente las relaciones si los campos tienen el mismo nombre y tipo.

---

## 📊 PASO 4: CONFIGURAR TABLA DE FECHAS (1 minuto)

1. En la **Vista de modelo**, click derecho en la tabla **"Calendario"**
2. Selecciona **"Marcar como tabla de fechas"**
3. Selecciona el campo **"Fecha"** como columna de fecha
4. Click en **"Aceptar"**

---

## 📈 PASO 5: CREAR MEDIDAS DAX (15 minutos)

Las medidas están en el archivo `TODAS_LAS_MEDIDAS_POR_TABLA.dax`.

### Cómo crear una medida:

1. Click derecho en la tabla donde quieres crear la medida
2. Selecciona **"Nueva medida"**
3. Copia y pega la fórmula desde el archivo `.dax`
4. Presiona **Enter** para confirmar

### Medidas principales por tabla:

**Tabla Puntualidad:**
- `Puntualidad %`
- `Puntualidad Display`
- `Registros Puntuales`
- `Total Registros Puntualidad`
- `Tasa Cumplimiento Puntualidad`
- `Promedio Min Retraso Llegada`
- `Total Retrasos`
- `Puntualidad Variacion`
- `Semaforo Puntualidad`

**Tabla Operativa_Ruta:**
- `Efectividad Global`
- `Efectividad Operativa PTL`
- `Efectividad Comercial`
- `Total Entregas Programadas`
- `Total Entregas Completadas`
- `Total Fallas PTL`
- `Total Fallas Comerciales`
- `Total Fallas Totales`
- `Tasa Fallas PTL`
- `Tasa Fallas Comerciales`
- `Total Incidencias`

**Tabla Merma:**
- `Merma %`
- `Total Kg Cargados`
- `Total Kg Devueltos`
- `Merma Variacion`

**Tabla Canastas:**
- `Total Cajas Entregadas`
- `Total Cajas Devueltas`
- `Saldo Total Cajas`
- `Tasa Devolucion Cajas`

**Tabla Incidencias:**
- `Total Incidencias Registradas`
- `Incidencias por Categoria`
- `Incidencias por Gravedad`

**Tabla Calendario:**
- `Total Dias`
- `Dias Habiles`
- `Dias del Mes Actual`
- `Dias del Mes Anterior`

**Tabla Global (crear en cualquier tabla):**
- `Total Rutas`
- `Total Choferes`
- `Total Coordinadores`

**💡 Tip:** Puedes crear todas las medidas de una vez copiando desde `TODAS_LAS_MEDIDAS_POR_TABLA.dax`. Hay 69 medidas en total.

---

## 💾 PASO 6: GUARDAR EL ARCHIVO

1. Click en **Archivo** → **Guardar como**
2. Nombra el archivo: `RG_Toledano_KPIs_Completo.pbix`
3. Guarda en: `C:\Users\Chris\Documents\PROYECTO POWERBI\`

---

## ✅ VERIFICACIÓN FINAL

Verifica que:

- ✅ Las 6 tablas estén cargadas
- ✅ Cada tabla (excepto Calendario) tenga la columna `Clave`
- ✅ Las 5 relaciones estén creadas (todas hacia Calendario)
- ✅ La tabla Calendario esté marcada como tabla de fechas
- ✅ Al menos algunas medidas estén creadas

---

## 🎨 PRÓXIMOS PASOS

1. Crear visualizaciones usando las medidas
2. Crear páginas del dashboard
3. Configurar filtros y segmentaciones
4. Aplicar formato y temas

---

## 📁 ARCHIVOS DE REFERENCIA

- `COLUMNAS_CLAVE_UNIFICADAS.dax` - Fórmulas para columnas Clave
- `TODAS_LAS_MEDIDAS_POR_TABLA.dax` - Todas las medidas DAX
- `PowerBI_Model_Completo.json` - Estructura completa del modelo
- `datos_powerbi/*.csv` - Archivos de datos

---

## ❓ ¿PROBLEMAS?

Si encuentras algún error:

1. Verifica que los archivos CSV estén en `datos_powerbi/`
2. Verifica que los tipos de datos sean correctos (Fecha debe ser tipo Fecha)
3. Verifica que las fórmulas DAX estén copiadas correctamente
4. Revisa los mensajes de error en Power BI Desktop

---

**¡Listo! Tu modelo Power BI está completo.** 🎉

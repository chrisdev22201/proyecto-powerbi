# GUÍA RÁPIDA - Tablero Power BI RG Toledano

## Archivos Generados

| Archivo | Descripción |
|---------|-------------|
| `datos_powerbi/*.csv` | Datos limpios listos para Power BI |
| `DAX_Measures.dax` | Todas las medidas DAX para KPIs |
| `PowerQuery_Scripts.pq` | Scripts M para conexión directa a Excel |
| `PowerBI_Model.json` | Configuración del modelo de datos |

---

## Pasos en Power BI Desktop

### 1. Cargar Datos (2 minutos)

1. Abrir **Power BI Desktop**
2. Click en **Obtener datos** → **Texto/CSV**
3. Navegar a: `C:\Users\Chris\Documents\PROYECTO POWERBI\datos_powerbi`
4. Cargar estos archivos en orden:
   - `Calendario.csv` (primero)
   - `Puntualidad.csv`
   - `Operativa_Ruta.csv`
   - `Merma.csv`
   - `Canastas.csv`
   - `Incidencias.csv`

### 2. Crear Relaciones (1 minuto)

En **Vista de modelo**:

```
Calendario [Fecha] ← → Puntualidad [Fecha]
Calendario [Fecha] ← → Operativa_Ruta [Fecha]
Calendario [Fecha] ← → Merma [Fecha]
Calendario [Fecha] ← → Canastas [Fecha]
Calendario [Fecha] ← → Incidencias [Fecha]
```

### 3. Crear Medidas DAX (5 minutos)

En cada tabla, click derecho → **Nueva medida** y copiar desde `DAX_Measures.dax`:

**Medidas Principales:**

```dax
// En tabla Puntualidad
Puntualidad % = AVERAGE(Puntualidad[Clasificación Puntualidad])

// En tabla Operativa_Ruta
Efectividad Comercial = 
DIVIDE(
    SUM(Operativa_Ruta[Entregas Completadas]) - SUM(Operativa_Ruta[Fallas Comerciales]),
    SUM(Operativa_Ruta[Entregas Programadas]), 0
)

Efectividad Operativa = 
DIVIDE(
    SUM(Operativa_Ruta[Entregas Completadas]) - SUM(Operativa_Ruta[Fallas PTL]),
    SUM(Operativa_Ruta[Entregas Programadas]), 0
)

// En tabla Merma
Merma % = AVERAGE(Merma[% Merma])

// En tabla Canastas
Canastas Saldo = SUM(Canastas[Saldo de Cajas])

// En tabla Operativa_Ruta
Total Incidencias = 
COUNTROWS(FILTER(Operativa_Ruta, Operativa_Ruta[Incidencias] = "SI"))
```

### 4. Crear Visualizaciones

**Página 1: Dashboard Principal**

| Visual | Tipo | Datos |
|--------|------|-------|
| KPI Cards (6) | Tarjeta | Una por cada medida principal |
| Tendencia | Línea | Eje: Mes, Valores: KPIs |
| Top Rutas | Barra | Eje: Ruta, Valores: Efectividad |
| Por Coordinador | Tabla | Coordinador + KPIs |

**Configuración de Cards:**

Para cada KPI card, configurar formato condicional:
- 🟢 Verde: cumple objetivo
- 🟡 Amarillo: cercano
- 🔴 Rojo: no cumple

### 5. Agregar Filtros

Arrastra a **Filtros de página**:
- Calendario[Año]
- Calendario[Mes]
- Operativa_Ruta[Coordinador]
- Operativa_Ruta[Ruta]

---

## Valores Actuales de KPIs

| KPI | Valor | Estado |
|-----|-------|--------|
| Puntualidad | 34.4% | 🔴 Bajo |
| Efect. Comercial | 75.6% | 🔴 Bajo |
| Efect. Operativa | 87.8% | 🟡 Regular |
| Merma | 0.04% | 🟢 Excelente |
| Canastas | -927 | 🔴 Déficit |
| Incidencias | 1 | 🟢 Bajo |

---

## Guardar

1. **Archivo** → **Guardar como**
2. Nombre: `RG_Toledano_KPIs.pbix`
3. Ubicación: `C:\Users\Chris\Documents\PROYECTO POWERBI`

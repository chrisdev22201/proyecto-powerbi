# Resumen de Medidas DAX por Tabla

## 📊 Tabla: Puntualidad

| Medida | Descripción | Tipo |
|--------|-------------|------|
| `Puntualidad %` | Promedio de clasificación de puntualidad | Porcentaje |
| `Puntualidad Display` | Puntualidad formateada como texto | Texto |
| `Registros Puntuales` | Conteo de registros que cumplen puntualidad | Entero |
| `Total Registros Puntualidad` | Total de registros en la tabla | Entero |
| `Tasa Cumplimiento Puntualidad` | Porcentaje de cumplimiento | Porcentaje |
| `Promedio Min Retraso Llegada` | Promedio de minutos de retraso | Decimal |
| `Total Retrasos` | Conteo de registros con retraso | Entero |
| `Puntualidad Variacion` | Variación vs mes anterior | Decimal |
| `Semaforo Puntualidad` | Indicador visual (🟢🟡🔴) | Texto |

---

## 📊 Tabla: Operativa_Ruta

### Efectividad
| Medida | Descripción | Tipo |
|--------|-------------|------|
| `Efectividad Comercial` | (Entregas - Fallas Comerciales) / Programadas | Decimal |
| `Efectividad Comercial %` | Efectividad formateada | Texto |
| `Efectividad Operativa` | (Entregas - Fallas PTL) / Programadas | Decimal |
| `Efectividad Operativa %` | Efectividad formateada | Texto |
| `Efectividad Global` | Entregas / Programadas | Decimal |

### Totales
| Medida | Descripción | Tipo |
|--------|-------------|------|
| `Total Entregas Programadas` | Suma de entregas programadas | Entero |
| `Total Entregas Completadas` | Suma de entregas completadas | Entero |
| `Total Fallas Totales` | Suma de fallas totales | Entero |
| `Total Fallas PTL` | Suma de fallas PTL | Entero |
| `Total Fallas Comerciales` | Suma de fallas comerciales | Entero |

### Tasas
| Medida | Descripción | Tipo |
|--------|-------------|------|
| `Tasa Fallas PTL` | Fallas PTL / Programadas | Decimal |
| `Tasa Fallas Comerciales` | Fallas Comerciales / Programadas | Decimal |
| `Tasa Incidencias` | Incidencias / Programadas | Decimal |

### Puntualidad
| Medida | Descripción | Tipo |
|--------|-------------|------|
| `% Puntualidad Salida` | Porcentaje de puntualidad en salida | Porcentaje |
| `Promedio Min Retraso Salida` | Promedio de minutos de retraso | Decimal |

### Incidencias
| Medida | Descripción | Tipo |
|--------|-------------|------|
| `Total Incidencias Operativa` | Conteo de incidencias | Entero |

### Variaciones
| Medida | Descripción | Tipo |
|--------|-------------|------|
| `Efect Comercial Variacion` | Variación efectividad comercial | Decimal |
| `Efect Operativa Variacion` | Variación efectividad operativa | Decimal |

### Semáforos
| Medida | Descripción | Tipo |
|--------|-------------|------|
| `Semaforo Efect Comercial` | Indicador visual | Texto |
| `Semaforo Efect Operativa` | Indicador visual | Texto |

---

## 📊 Tabla: Merma

| Medida | Descripción | Tipo |
|--------|-------------|------|
| `Merma Promedio %` | Promedio de porcentaje de merma | Porcentaje |
| `Merma Display` | Merma formateada | Texto |
| `Total Kg Cargados` | Suma de kg cargados | Decimal |
| `Total Kg Devueltos` | Suma de kg devueltos | Decimal |
| `Merma Calculada %` | Merma calculada manualmente | Porcentaje |
| `Observaciones Merma` | Conteo de observaciones | Entero |
| `Total Registros Merma` | Total de registros | Entero |
| `Merma Variacion` | Variación vs mes anterior | Decimal |
| `Semaforo Merma` | Indicador visual | Texto |

---

## 📊 Tabla: Canastas

| Medida | Descripción | Tipo |
|--------|-------------|------|
| `Canastas Saldo Total` | Saldo total de cajas agrícolas | Entero |
| `Canastas Entregadas` | Suma de cajas entregadas | Entero |
| `Canastas Devueltas` | Suma de cajas devueltas | Entero |
| `Canastas Postura Entregadas` | Suma de cajas de postura entregadas | Entero |
| `Canastas Postura Devueltas` | Suma de cajas de postura devueltas | Entero |
| `Saldo Postura` | Saldo de cajas de postura | Entero |
| `Canastas Tasa Devolucion` | Tasa de devolución agrícolas | Decimal |
| `Canastas Postura Tasa Devolucion` | Tasa de devolución postura | Decimal |
| `Observaciones Canastas` | Conteo de observaciones | Entero |
| `Total Registros Canastas` | Total de registros | Entero |
| `Canastas Saldo Variacion` | Variación vs mes anterior | Decimal |
| `Semaforo Canastas` | Indicador visual | Texto |

---

## 📊 Tabla: Incidencias

| Medida | Descripción | Tipo |
|--------|-------------|------|
| `Total Incidencias Detalle` | Total de incidencias | Entero |
| `Incidencias Graves` | Conteo de incidencias graves | Entero |
| `Incidencias Medias` | Conteo de incidencias medias | Entero |
| `Incidencias Bajas` | Conteo de incidencias bajas | Entero |
| `Tasa Incidencias Graves` | Porcentaje de incidencias graves | Decimal |
| `Incidencias EPP` | Conteo de incidencias EPP | Entero |
| `Incidencias Seguridad` | Conteo de incidencias de seguridad | Entero |

---

## 📊 Tabla: Calendario

| Medida | Descripción | Tipo |
|--------|-------------|------|
| `Fecha Actual` | Última fecha con datos | Fecha |
| `Año Actual` | Año de la fecha actual | Entero |
| `Mes Actual` | Mes de la fecha actual | Texto |
| `Semana Actual` | Semana de la fecha actual | Entero |
| `Primer Dia Mes` | Primer día del mes actual | Fecha |
| `Ultimo Dia Mes` | Último día del mes actual | Fecha |

---

## 📊 Medidas Globales (Cualquier Tabla)

| Medida | Descripción | Tipo |
|--------|-------------|------|
| `Total Rutas` | Conteo de rutas únicas | Entero |
| `Total Choferes` | Conteo de choferes únicos | Entero |
| `Total Coordinadores` | Conteo de coordinadores únicos | Entero |
| `Promedio Entregas por Ruta` | Promedio de entregas | Decimal |
| `Promedio Entregas por Chofer` | Promedio de entregas | Decimal |
| `KPI Score General` | Score consolidado (0-1) | Decimal |

---

## 📋 Cómo Usar

1. **Abre Power BI Desktop**
2. **Selecciona la tabla** donde quieres crear la medida
3. **Click derecho** → **Nueva medida**
4. **Copia y pega** la fórmula del archivo `TODAS_LAS_MEDIDAS_POR_TABLA.dax`
5. **Confirma** con Enter

## ⚠️ Notas Importantes

- Las medidas que usan `Calendario[Fecha]` requieren que la tabla Calendario esté relacionada
- Las medidas de variación comparan con el mes anterior
- Los semáforos usan emojis (🟢🟡🔴) para indicadores visuales
- Algunas medidas pueden requerir ajustes según tus datos específicos

## 📁 Archivos

- `TODAS_LAS_MEDIDAS_POR_TABLA.dax`: Todas las fórmulas DAX
- `RESUMEN_MEDIDAS_POR_TABLA.md`: Este resumen

# Verificación de Relaciones - TOLEDANO3.pbix

## Relaciones Esperadas en el Modelo

Según el modelo definido en `PowerBI_Model.json`, las siguientes relaciones **DEBEN** estar configuradas:

### Relaciones con Tabla Calendario (Tabla de Fechas)

1. **Puntualidad → Calendario**
   - Campo origen: `Puntualidad[Fecha]`
   - Campo destino: `Calendario[Fecha]`
   - Tipo: Uno a Muchos (1:N)
   - Dirección del filtro: Ambos (o desde Calendario hacia Puntualidad)
   - Cardinalidad: Calendario (1) → Puntualidad (Muchos)

2. **Operativa_Ruta → Calendario**
   - Campo origen: `Operativa_Ruta[Fecha]`
   - Campo destino: `Calendario[Fecha]`
   - Tipo: Uno a Muchos (1:N)
   - Dirección del filtro: Ambos (o desde Calendario hacia Operativa_Ruta)
   - Cardinalidad: Calendario (1) → Operativa_Ruta (Muchos)

3. **Merma → Calendario**
   - Campo origen: `Merma[Fecha]`
   - Campo destino: `Calendario[Fecha]`
   - Tipo: Uno a Muchos (1:N)
   - Dirección del filtro: Ambos (o desde Calendario hacia Merma)
   - Cardinalidad: Calendario (1) → Merma (Muchos)

4. **Canastas → Calendario**
   - Campo origen: `Canastas[Fecha]`
   - Campo destino: `Calendario[Fecha]`
   - Tipo: Uno a Muchos (1:N)
   - Dirección del filtro: Ambos (o desde Calendario hacia Canastas)
   - Cardinalidad: Calendario (1) → Canastas (Muchos)

5. **Incidencias → Calendario**
   - Campo origen: `Incidencias[Fecha]`
   - Campo destino: `Calendario[Fecha]`
   - Tipo: Uno a Muchos (1:N)
   - Dirección del filtro: Ambos (o desde Calendario hacia Incidencias)
   - Cardinalidad: Calendario (1) → Incidencias (Muchos)

## Cómo Verificar las Relaciones en Power BI Desktop

### Método 1: Vista de Modelo

1. Abre **TOLEDANO3.pbix** en Power BI Desktop
2. En el panel izquierdo, haz clic en el icono de **Vista de modelo** (tercer icono)
3. Verifica que veas **6 tablas**: Calendario, Puntualidad, Operativa_Ruta, Merma, Canastas, Incidencias
4. Verifica que **todas las tablas** estén conectadas a **Calendario** mediante líneas
5. Las líneas deben ir desde cada tabla hacia **Calendario** por el campo **Fecha**

### Método 2: Administrar Relaciones

1. En la pestaña **Inicio**, haz clic en **Administrar relaciones**
2. Deberías ver una lista con **5 relaciones** (una por cada tabla hacia Calendario)
3. Verifica que cada relación muestre:
   - Tabla 1: Nombre de la tabla (Puntualidad, Operativa_Ruta, etc.)
   - Campo 1: **Fecha**
   - Tabla 2: **Calendario**
   - Campo 2: **Fecha**
   - Cardinalidad: **Uno a muchos (1:N)** o **Muchos a uno (N:1)**
   - Dirección del filtro cruzado: **Ambos** o **Unidireccional** (desde Calendario)

## Problemas Comunes y Soluciones

### ❌ Problema: Falta una relación
**Solución**: 
- Haz clic derecho en el campo `Fecha` de la tabla sin relación
- Selecciona **Administrar relaciones**
- Crea nueva relación con `Calendario[Fecha]`

### ❌ Problema: Relación incorrecta (campos diferentes)
**Solución**:
- Elimina la relación incorrecta
- Arrastra `Fecha` de la tabla hacia `Fecha` de Calendario en la Vista de modelo

### ❌ Problema: Cardinalidad incorrecta
**Solución**:
- En Administrar relaciones, edita la relación
- Verifica que sea **Muchos a Uno (N:1)** desde la tabla hacia Calendario
- O **Uno a Muchos (1:N)** desde Calendario hacia la tabla

### ❌ Problema: Dirección del filtro incorrecta
**Solución**:
- Edita la relación
- Configura la dirección del filtro cruzado como **Ambos** o **Unidireccional** desde Calendario hacia la tabla

## Relaciones Adicionales Posibles (Opcionales)

Si necesitas relacionar tablas entre sí (no solo con Calendario), considera:

- **Puntualidad ↔ Operativa_Ruta**: Por `Fecha`, `Ruta`, `Chofer` (combinación)
- **Operativa_Ruta ↔ Merma**: Por `Fecha`, `Ruta`, `Chofer` (combinación)
- **Operativa_Ruta ↔ Canastas**: Por `Fecha`, `Ruta` (combinación)

⚠️ **Nota**: Estas relaciones adicionales pueden crear relaciones circulares. Es mejor mantener solo las relaciones con Calendario y usar medidas DAX para cálculos cruzados.

## Verificación Final

✅ **Checklist de Verificación**:

- [ ] Todas las 5 tablas están relacionadas con Calendario
- [ ] Todas las relaciones usan el campo `Fecha`
- [ ] La cardinalidad es correcta (1:N o N:1)
- [ ] La dirección del filtro permite filtrar desde Calendario
- [ ] No hay relaciones duplicadas
- [ ] No hay relaciones circulares problemáticas
- [ ] Las medidas DAX funcionan correctamente con las relaciones

## Script de Verificación Automática

Ejecuta `verificar_relaciones.py` para obtener un reporte detallado de las relaciones esperadas vs. las configuradas.

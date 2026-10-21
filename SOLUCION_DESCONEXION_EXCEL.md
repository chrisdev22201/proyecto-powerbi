# Solución: Desconexión de Power BI al Abrir Excel

## 🔴 Problema

Cuando abres el archivo Excel (`Matriz_KPIs_Toledano_PTL-DRIVE.xlsb`) mientras Power BI está cargado, la conexión se desconecta porque Excel bloquea el archivo en modo exclusivo.

## ✅ Solución Recomendada: Usar Archivos CSV

La mejor solución es cambiar Power BI para que use los archivos CSV en lugar del Excel directamente. Los CSV ya están generados y listos en la carpeta `datos_powerbi/`.

### Pasos para Cambiar a CSV en Power BI

1. **Abre TOLEDANO3.pbix en Power BI Desktop**

2. **Elimina las conexiones actuales a Excel:**
   - Ve a la pestaña **Inicio**
   - Haz clic en **Transformar datos** (o **Editar consultas**)
   - En el panel izquierdo, verás las consultas actuales
   - Para cada consulta que apunte a Excel:
     - Haz clic derecho en la consulta
     - Selecciona **Eliminar**

3. **Crea nuevas conexiones a CSV:**
   - En Power Query Editor, haz clic en **Nueva fuente** → **Archivo** → **Texto/CSV**
   - Navega a: `C:\Users\Chris\Documents\PROYECTO POWERBI\datos_powerbi`
   - Carga estos archivos en orden:
     - `Calendario.csv` (primero)
     - `Puntualidad.csv`
     - `Operativa_Ruta.csv`
     - `Merma.csv`
     - `Canastas.csv`
     - `Incidencias.csv`

4. **Verifica las transformaciones:**
   - Asegúrate de que los tipos de datos sean correctos
   - Verifica que las fechas estén en formato fecha
   - Haz clic en **Cerrar y aplicar**

5. **Verifica las relaciones:**
   - Ve a la **Vista de modelo**
   - Verifica que todas las tablas estén relacionadas con Calendario por el campo `Fecha`

6. **Guarda el archivo:**
   - Archivo → Guardar

## 🔄 Alternativa: Configurar Excel para Lectura Compartida

Si prefieres seguir usando Excel directamente:

### Opción A: Abrir Excel en Modo de Solo Lectura

1. Cierra Power BI Desktop
2. Abre Excel en modo de solo lectura:
   - Click derecho en `Matriz_KPIs_Toledano_PTL-DRIVE.xlsb`
   - Selecciona **Abrir** → **Solo lectura**
3. Abre Power BI Desktop nuevamente

### Opción B: Configurar Power Query para No Bloquear Excel

1. En Power Query Editor, para cada consulta de Excel:
   - Haz clic derecho en la consulta
   - Selecciona **Propiedades de consulta**
   - Marca la opción **Permitir acceso en segundo plano**
   - Desmarca **Incluir en informe de actualización** (si no necesitas actualización automática)

⚠️ **Nota**: Esta opción puede causar problemas si el Excel se modifica mientras Power BI está abierto.

## 📋 Ventajas de Usar CSV

✅ **Ventajas:**
- No hay conflictos de bloqueo de archivos
- Puedes abrir Excel y Power BI simultáneamente
- Los CSV son más rápidos de cargar
- No dependes del archivo Excel original
- Los datos están "congelados" en el momento de la exportación

⚠️ **Desventajas:**
- Necesitas regenerar los CSV cuando actualices el Excel
- Los datos no se actualizan automáticamente

## 🔄 Actualizar CSV desde Excel

Cuando actualices el Excel y necesites regenerar los CSV:

```powershell
cd "C:\Users\Chris\Documents\PROYECTO POWERBI"
python preparar_datos.py
```

Luego en Power BI:
- Transformar datos → Click derecho en cada tabla → **Actualizar**

## 🎯 Recomendación Final

**Usa CSV** para evitar problemas de desconexión. Es la solución más estable y te permite trabajar con ambos archivos simultáneamente.

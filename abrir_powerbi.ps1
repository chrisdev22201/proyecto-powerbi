# Script para abrir Power BI y cargar datos
# Ejecutar en PowerShell como administrador

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "  CONFIGURACIÓN POWER BI - RG TOLEDANO" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan

$projectPath = "C:\Users\Chris\Documents\PROYECTO POWERBI"
$datosPath = "$projectPath\datos_powerbi"

# Verificar que existan los archivos
Write-Host "`nVerificando archivos CSV..." -ForegroundColor Yellow
$csvFiles = @(
    "Calendario.csv",
    "Puntualidad.csv", 
    "Operativa_Ruta.csv",
    "Merma.csv",
    "Canastas.csv",
    "Incidencias.csv"
)

foreach ($file in $csvFiles) {
    $fullPath = Join-Path $datosPath $file
    if (Test-Path $fullPath) {
        Write-Host "  ✓ $file" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $file NO ENCONTRADO" -ForegroundColor Red
    }
}

Write-Host "`n================================================" -ForegroundColor Cyan
Write-Host "  INSTRUCCIONES PARA POWER BI DESKTOP" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan

Write-Host @"

En Power BI Desktop que tienes abierto:

1. CARGAR DATOS:
   - Click en 'Obtener datos' > 'Texto/CSV'
   - Navega a: $datosPath
   - Carga PRIMERO: Calendario.csv
   - Luego carga los demás CSVs

2. CREAR RELACIONES (Vista de Modelo):
   - Conecta cada tabla con Calendario por el campo 'Fecha'

3. CREAR MEDIDAS:
   - Abre el archivo DAX_Measures.dax
   - Copia y pega cada medida en Power BI

4. GUARDAR:
   - Archivo > Guardar como > RG_Toledano_KPIs.pbix

"@ -ForegroundColor White

# Abrir la carpeta de datos
Write-Host "Abriendo carpeta de datos..." -ForegroundColor Yellow
Start-Process explorer.exe $datosPath

# Abrir la guía rápida
Write-Host "Abriendo guía rápida..." -ForegroundColor Yellow
Start-Process notepad.exe "$projectPath\GUIA_RAPIDA.md"

Write-Host "`n¡Listo! Sigue las instrucciones en pantalla." -ForegroundColor Green

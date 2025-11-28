# Script para ejecutar el servidor Django de la Tienda Online
# Ejecutar desde PowerShell: .\ejecutar_tienda_online.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Tienda Online - Servidor Django" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Configurar PYTHONPATH
$env:PYTHONPATH = "C:\Users\manue\Proyecto Hormiguero"
Write-Host "PYTHONPATH configurado" -ForegroundColor Green

# Verificar que Django esté instalado
Write-Host "Verificando instalación de Django..." -ForegroundColor Yellow
python -c "import django; print(f'Django {django.get_version()} instalado correctamente')" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Django no está instalado. Ejecuta: pip install -r requirements_django.txt" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Iniciando servidor Django..." -ForegroundColor Green
Write-Host "Servidor disponible en: http://localhost:8000" -ForegroundColor Cyan
Write-Host "Presiona Ctrl+C para detener el servidor" -ForegroundColor Yellow
Write-Host ""

# Ejecutar el servidor
python tienda_online/manage.py runserver


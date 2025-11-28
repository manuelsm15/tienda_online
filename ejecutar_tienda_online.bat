@echo off
REM Script para ejecutar el servidor Django de la Tienda Online
REM Ejecutar desde CMD: ejecutar_tienda_online.bat

echo ========================================
echo   Tienda Online - Servidor Django
echo ========================================
echo.

REM Configurar PYTHONPATH
set PYTHONPATH=C:\Users\manue\Proyecto Hormiguero

echo PYTHONPATH configurado
echo.
echo Iniciando servidor Django...
echo Servidor disponible en: http://localhost:8000
echo Presiona Ctrl+C para detener el servidor
echo.

REM Ejecutar el servidor
python tienda_online\manage.py runserver

pause


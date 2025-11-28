@echo off
REM Script para crear la base de datos de la Tienda Online
REM Usa sqlcmd para ejecutar el script SQL

echo ============================================================
echo   Creacion de Base de Datos - Tienda Online
echo ============================================================
echo.

REM Configurar variables (ajusta estos valores según tu configuración)
set SERVER=localhost
set USER=sa
set PASSWORD=TuPasswordAqui
set SCRIPT=scripts\crear_bd_tienda_online.sql

echo Configuracion:
echo   Servidor: %SERVER%
echo   Usuario: %USER%
echo   Script: %SCRIPT%
echo.

REM Verificar que el script existe
if not exist "%SCRIPT%" (
    echo ERROR: No se encontro el archivo %SCRIPT%
    pause
    exit /b 1
)

echo Ejecutando script SQL...
echo.

REM Ejecutar el script SQL
sqlcmd -S %SERVER% -U %USER% -P %PASSWORD% -i "%SCRIPT%" -b

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ============================================================
    echo   Base de datos creada exitosamente!
    echo ============================================================
    echo.
    echo Base de datos: DB_TiendaOnline
    echo Esquema: SC_TiendaOline
    echo.
    echo Tablas creadas:
    echo   - T_Usuario
    echo   - T_Direccion
    echo   - T_Producto
    echo   - T_Carrito
    echo   - T_Pedido
    echo.
    echo La base de datos esta lista para usar con Django.
) else (
    echo.
    echo ============================================================
    echo   ERROR: Fallo la creacion de la base de datos
    echo ============================================================
    echo.
    echo Verifica:
    echo   1. Que SQL Server este ejecutandose
    echo   2. Que el usuario y contraseña sean correctos
    echo   3. Que el ODBC Driver 17 for SQL Server este instalado
    echo   4. Que la autenticacion SQL este habilitada
    echo.
    echo NOTA: Edita este archivo .bat y cambia PASSWORD=TuPasswordAqui
    echo        por tu contraseña real de SQL Server
)

echo.
pause


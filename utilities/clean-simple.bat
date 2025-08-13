@echo off
REM Script batch simplificado para remover iconos
setlocal

if "%1"=="" (
    echo.
    echo 🧹 REMOVEDOR DE ICONOS EN CODIGO
    echo ================================
    echo.
    echo Uso simple:
    echo   clean-simple.bat archivo.py          - Crear version limpia
    echo   clean-simple.bat archivo.py inplace  - Modificar archivo original
    echo   clean-simple.bat archivo.py preview  - Solo mostrar cambios
    echo.
    goto :end
)

set FILE=%1
set MODE=%2

echo.
echo 🧹 Iniciando limpieza de iconos...
echo.

REM Verificar Python
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo ❌ Python no encontrado. Instale Python primero.
    goto :end
)

if "%MODE%"=="preview" (
    echo 🔍 Modo PREVIEW - No se modificaran archivos
    python remove_icons.py "%FILE%" --preview
) else if "%MODE%"=="inplace" (
    echo ⚠️  Modo IN-PLACE - Se modificara el archivo original
    python remove_icons.py "%FILE%" --in-place
) else (
    echo 📄 Modo NORMAL - Se creara archivo _clean
    python remove_icons.py "%FILE%"
)

echo.
echo ✅ Proceso completado

:end
pause

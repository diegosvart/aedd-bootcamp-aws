@echo off
REM Script batch para usar el removedor de iconos de forma sencilla
REM Utilidad para limpiar archivos de código con emojis

setlocal enabledelayedexpansion

if "%~1"=="" (
    echo.
    echo 🧹 REMOVEDOR DE ICONOS EN CODIGO
    echo ================================
    echo.
    echo Uso: clean-icons.bat [archivo] [opciones]
    echo.
    echo Opciones:
    echo   archivo              - Archivo a limpiar
    echo   -d directorio        - Procesar directorio completo
    echo   -r                   - Recursivo (con -d)
    echo   -p                   - Solo preview, no modificar
    echo   -i                   - Modificar en lugar (in-place)
    echo   -nb                  - No crear backup
    echo.
    echo Ejemplos:
    echo   clean-icons.bat archivo.py
    echo   clean-icons.bat archivo.py -i
    echo   clean-icons.bat archivo.py -p
    echo   clean-icons.bat -d scripts -r
    echo   clean-icons.bat -d . -r -i
    echo.
    goto :end
)

REM Determinar qué script usar
set PYTHON_SCRIPT=%~dp0remove_icons.py
set POWERSHELL_SCRIPT=%~dp0Remove-Icons.ps1

REM Verificar si Python está disponible
python --version >nul 2>&1
if %ERRORLEVEL% equ 0 (
    set USE_PYTHON=1
) else (
    set USE_PYTHON=0
)

REM Construir argumentos
set ARGS=
set FILE_ARG=
set DIR_ARG=
set PREVIEW_FLAG=
set INPLACE_FLAG=
set RECURSIVE_FLAG=
set NOBACKUP_FLAG=

:parse_args
if "%~1"=="" goto :execute

if "%~1"=="-d" (
    set DIR_ARG=%~2
    shift
    shift
    goto :parse_args
)

if "%~1"=="-p" (
    set PREVIEW_FLAG=1
    shift
    goto :parse_args
)

if "%~1"=="-i" (
    set INPLACE_FLAG=1
    shift
    goto :parse_args
)

if "%~1"=="-r" (
    set RECURSIVE_FLAG=1
    shift
    goto :parse_args
)

if "%~1"=="-nb" (
    set NOBACKUP_FLAG=1
    shift
    goto :parse_args
)

REM Si no es una opción, es el archivo
if "!FILE_ARG!"=="" (
    set FILE_ARG=%~1
)
shift
goto :parse_args

:execute
echo.
echo 🧹 Iniciando limpieza de iconos...
echo.

if "!USE_PYTHON!"=="1" (
    REM Usar script de Python
    if not "!FILE_ARG!"=="" (
        set CMD=python "!PYTHON_SCRIPT!" "!FILE_ARG!"
        if "!PREVIEW_FLAG!"=="1" set CMD=!CMD! --preview
        if "!INPLACE_FLAG!"=="1" set CMD=!CMD! --in-place
        if "!NOBACKUP_FLAG!"=="1" set CMD=!CMD! --no-backup
    ) else if not "!DIR_ARG!"=="" (
        set CMD=python "!PYTHON_SCRIPT!" --directory "!DIR_ARG!"
        if "!RECURSIVE_FLAG!"=="1" set CMD=!CMD! --recursive
        if "!PREVIEW_FLAG!"=="1" set CMD=!CMD! --preview
        if "!INPLACE_FLAG!"=="1" set CMD=!CMD! --in-place
        if "!NOBACKUP_FLAG!"=="1" set CMD=!CMD! --no-backup
    ) else (
        echo ❌ ERROR: Debe especificar un archivo o directorio
        goto :end
    )
    
    echo 🐍 Usando Python: !CMD!
    echo.
    !CMD!
    
) else (
    REM Usar script de PowerShell
    if not "!FILE_ARG!"=="" (
        set CMD=powershell -ExecutionPolicy Bypass -File "!POWERSHELL_SCRIPT!" -FilePath "!FILE_ARG!"
        if "!PREVIEW_FLAG!"=="1" set CMD=!CMD! -Preview
        if "!INPLACE_FLAG!"=="1" set CMD=!CMD! -InPlace
        if "!NOBACKUP_FLAG!"=="1" set CMD=!CMD! -NoBackup
    ) else if not "!DIR_ARG!"=="" (
        set CMD=powershell -ExecutionPolicy Bypass -File "!POWERSHELL_SCRIPT!" -DirectoryPath "!DIR_ARG!"
        if "!RECURSIVE_FLAG!"=="1" set CMD=!CMD! -Recursive
        if "!PREVIEW_FLAG!"=="1" set CMD=!CMD! -Preview
        if "!INPLACE_FLAG!"=="1" set CMD=!CMD! -InPlace
        if "!NOBACKUP_FLAG!"=="1" set CMD=!CMD! -NoBackup
    ) else (
        echo ❌ ERROR: Debe especificar un archivo o directorio
        goto :end
    )
    
    echo ⚡ Usando PowerShell: !CMD!
    echo.
    !CMD!
)

echo.
echo ✅ Proceso completado

:end
pause

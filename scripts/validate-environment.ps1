# Validador de Entorno - Bootcamp AWS System
# Verifica que todo esté configurado correctamente antes de usar el sistema

Write-Host "VALIDADOR DE ENTORNO - BOOTCAMP AWS SYSTEM" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

$rootPath = Split-Path -Parent $PSScriptRoot
$allGood = $true

function Test-FileStructure {
    Write-Host "Verificando estructura de archivos..." -ForegroundColor Yellow
    
    $requiredFiles = @{
        "README.MD" = "Archivo principal de documentación"
        "data\tracking.json" = "Base de datos de seguimiento"
        "dashboard.md" = "Dashboard de progreso"
        "progreso.md" = "Archivo de progreso detallado"
        "scripts\tracker.py" = "Script principal Python"
        "scripts\tracker.ps1" = "Script PowerShell básico"
        "scripts\content-analyzer.ps1" = "Analizador de contenido"
        "scripts\generate-dashboard.ps1" = "Generador de dashboard"
        "scripts\run-tests.ps1" = "Suite de pruebas"
        "recursos\plantilla-clase.md" = "Plantilla para clases"
        "recursos\enlaces-utiles.md" = "Enlaces de referencia"
        "recursos\guia-seguimiento.md" = "Guía del sistema"
        "recursos\guia-analisis-contenido.md" = "Guía de análisis"
        "ejemplos\clase-01-contenido.txt" = "Contenido de ejemplo"
    }
    
    $requiredDirectories = @(
        "clases", "proyectos", "laboratorios", 
        "certificaciones", "recursos", "scripts", 
        "evidencias", "ejemplos"
    )
    
    # Verificar archivos
    foreach ($file in $requiredFiles.Keys) {
        $fullPath = Join-Path $rootPath $file
        if (Test-Path $fullPath) {
            Write-Host "   OK $file" -ForegroundColor Green
        } else {
            Write-Host "   ERROR $file - $($requiredFiles[$file])" -ForegroundColor Red
            $script:allGood = $false
        }
    }
    
    # Verificar directorios
    Write-Host ""
    Write-Host "Verificando directorios..." -ForegroundColor Yellow
    foreach ($dir in $requiredDirectories) {
        $fullPath = Join-Path $rootPath $dir
        if (Test-Path $fullPath -PathType Container) {
            Write-Host "   OK $dir/" -ForegroundColor Green
        } else {
            Write-Host "   ERROR $dir/ - Directorio faltante" -ForegroundColor Red
            $script:allGood = $false
        }
    }
}

function Test-PythonEnvironment {
    Write-Host ""
    Write-Host "Verificando entorno Python..." -ForegroundColor Yellow
    
    try {
        $pythonVersion = & python --version 2>&1
        if ($pythonVersion -match "Python (\d+)\.(\d+)") {
            $major = [int]$matches[1]
            $minor = [int]$matches[2]
            
            if ($major -ge 3 -and $minor -ge 7) {
                Write-Host "   OK Python $pythonVersion (Compatible)" -ForegroundColor Green
            } else {
                Write-Host "   WARN Python $pythonVersion (Recomendado: 3.7+)" -ForegroundColor Yellow
            }
        } else {
            Write-Host "   ERROR No se pudo determinar la version de Python" -ForegroundColor Red
            $script:allGood = $false
        }
    }
    catch {
        Write-Host "   ERROR Python no encontrado en el PATH" -ForegroundColor Red
        Write-Host "   INFO Instalar Python desde: https://python.org" -ForegroundColor Cyan
        $script:allGood = $false
    }
    
    # Verificar módulos Python requeridos
    $requiredModules = @("json", "datetime", "pathlib")
    foreach ($module in $requiredModules) {
        try {
            & python -c "import $module" 2>$null
            Write-Host "   OK Modulo Python: $module" -ForegroundColor Green
        }
        catch {
            Write-Host "   ERROR Modulo Python faltante: $module" -ForegroundColor Red
            $script:allGood = $false
        }
    }
}

function Test-PowerShellEnvironment {
    Write-Host ""
    Write-Host "Verificando entorno PowerShell..." -ForegroundColor Yellow
    
    $psVersion = $PSVersionTable.PSVersion
    Write-Host "   OK PowerShell $($psVersion.Major).$($psVersion.Minor)" -ForegroundColor Green
    
    # Verificar politica de ejecucion
    $executionPolicy = Get-ExecutionPolicy
    if ($executionPolicy -eq "Restricted") {
        Write-Host "   WARN Politica de ejecucion: $executionPolicy" -ForegroundColor Yellow
        Write-Host "   INFO Para ejecutar scripts: Set-ExecutionPolicy RemoteSigned -Scope CurrentUser" -ForegroundColor Cyan
    } else {
        Write-Host "   OK Politica de ejecucion: $executionPolicy" -ForegroundColor Green
    }
}

function Test-JsonData {
    Write-Host ""
    Write-Host "Verificando integridad de datos..." -ForegroundColor Yellow
    
    $trackingFile = Join-Path $rootPath "data\tracking.json"
    if (Test-Path $trackingFile) {
        try {
            $data = Get-Content $trackingFile | ConvertFrom-Json
            
            # Verificar estructura básica
            $requiredSections = @("bootcamp_info", "sessions", "modules")
            foreach ($section in $requiredSections) {
                if ($data.$section) {
                    Write-Host "   OK Seccion: $section" -ForegroundColor Green
                } else {
                    Write-Host "   ERROR Seccion faltante: $section" -ForegroundColor Red
                    $script:allGood = $false
                }
            }
            
            # Estadisticas
            $sessionCount = $data.sessions.PSObject.Properties.Count
            $moduleCount = $data.modules.PSObject.Properties.Count
            Write-Host "   INFO Sesiones configuradas: $sessionCount" -ForegroundColor Cyan
            Write-Host "   INFO Modulos configurados: $moduleCount" -ForegroundColor Cyan
            
        }
        catch {
            Write-Host "   ERROR Error parseando data\tracking.json: $_" -ForegroundColor Red
            $script:allGood = $false
        }
    }
}

function Test-ScriptFunctionality {
    Write-Host ""
    Write-Host "Verificando funcionalidad basica de scripts..." -ForegroundColor Yellow
    
    Push-Location $rootPath
    
    try {
        # Test tracker.py
        try {
            $output = & python "scripts\tracker.py" 2>&1
            if ($output -match "Uso: python tracker.py") {
                Write-Host "   OK tracker.py - Funcional" -ForegroundColor Green
            } else {
                Write-Host "   ERROR tracker.py - Error en help" -ForegroundColor Red
                $script:allGood = $false
            }
        }
        catch {
            Write-Host "   ERROR tracker.py - No ejecutable: $_" -ForegroundColor Red
            $script:allGood = $false
        }
        
        # Test content-analyzer.ps1
        try {
            $analyzerScript = "scripts\content-analyzer.ps1"
            if (Test-Path $analyzerScript) {
                Write-Host "   OK content-analyzer.ps1 - Presente" -ForegroundColor Green
            } else {
                Write-Host "   ERROR content-analyzer.ps1 - Faltante" -ForegroundColor Red
                $script:allGood = $false
            }
        }
        catch {
            Write-Host "   ERROR Error verificando content-analyzer.ps1" -ForegroundColor Red
            $script:allGood = $false
        }
        
    }
    finally {
        Pop-Location
    }
}

function Show-QuickStartGuide {
    Write-Host ""
    Write-Host "GUIA DE INICIO RAPIDO" -ForegroundColor Cyan
    Write-Host "=====================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Para empezar a usar el sistema:" -ForegroundColor White
    Write-Host ""
    Write-Host "1. Ver estado actual:" -ForegroundColor Yellow
    Write-Host "   .\scripts\content-analyzer.ps1 status" -ForegroundColor Gray
    Write-Host ""
    Write-Host "2. Iniciar una sesion:" -ForegroundColor Yellow
    Write-Host "   .\scripts\content-analyzer.ps1 start clase-01" -ForegroundColor Gray
    Write-Host ""
    Write-Host "3. Cargar clase anterior:" -ForegroundColor Yellow
    Write-Host "   .\scripts\content-analyzer.ps1 load clase-01 'ruta\archivo.txt'" -ForegroundColor Gray
    Write-Host ""
    Write-Host "4. Ejecutar pruebas completas:" -ForegroundColor Yellow
    Write-Host "   .\scripts\run-tests.ps1 -RunAll" -ForegroundColor Gray
    Write-Host ""
    Write-Host "5. Generar dashboard:" -ForegroundColor Yellow
    Write-Host "   .\scripts\generate-dashboard.ps1" -ForegroundColor Gray
    Write-Host ""
}

function Show-ValidationResult {
    Write-Host ""
    Write-Host "RESULTADO DE LA VALIDACION" -ForegroundColor Cyan
    Write-Host "===========================" -ForegroundColor Cyan
    
    if ($script:allGood) {
        Write-Host ""
        Write-Host "VALIDACION EXITOSA!" -ForegroundColor Green
        Write-Host "El sistema esta completamente configurado y listo para usar." -ForegroundColor Green
        Write-Host ""
        Show-QuickStartGuide
    } else {
        Write-Host ""
        Write-Host "VALIDACION CON PROBLEMAS" -ForegroundColor Yellow
        Write-Host "Algunos componentes necesitan atencion antes de usar el sistema." -ForegroundColor Yellow
        Write-Host ""
        Write-Host "Revisa los elementos marcados con ERROR arriba." -ForegroundColor Red
        Write-Host "Ejecuta .\scripts\run-tests.ps1 -RunAll despues de corregir." -ForegroundColor Cyan
    }
}

# Ejecutar todas las validaciones
Test-FileStructure
Test-PythonEnvironment  
Test-PowerShellEnvironment
Test-JsonData
Test-ScriptFunctionality
Show-ValidationResult

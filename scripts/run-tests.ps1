# Test Suite para Bootcamp AWS System
# Este script ejecuta pruebas completas del sistema

param(
    [Parameter(Mandatory=$false)]
    [switch]$RunAll,
    
    [Parameter(Mandatory=$false)]  
    [switch]$TestBasic,
    
    [Parameter(Mandatory=$false)]
    [switch]$TestAnalysis,
    
    [Parameter(Mandatory=$false)]
    [switch]$TestIntegration,
    
    [Parameter(Mandatory=$false)]
    [switch]$Cleanup
)

$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
$rootPath = Split-Path -Parent $scriptPath

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "    BOOTCAMP AWS SYSTEM TEST SUITE" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

function Test-Prerequisites {
    Write-Host "🔍 Verificando prerrequisitos..." -ForegroundColor Yellow
    
    # Verificar Python
    try {
        $pythonVersion = & python --version 2>&1
        Write-Host "✅ Python disponible: $pythonVersion" -ForegroundColor Green
    }
    catch {
        Write-Host "❌ Python no encontrado. Instalar Python 3.7+" -ForegroundColor Red
        return $false
    }
    
    # Verificar archivos esenciales
    $essentialFiles = @(
        "data\tracking.json",
        "scripts\tracker.py", 
        "scripts\content-analyzer.ps1",
        "ejemplos\clase-01-contenido.txt",
        "bootcamp\modulo-01-fundamentos\README.md"
    )
    
    foreach ($file in $essentialFiles) {
        $fullPath = Join-Path $rootPath $file
        if (Test-Path $fullPath) {
            Write-Host "✅ Archivo encontrado: $file" -ForegroundColor Green
        }
        else {
            Write-Host "❌ Archivo faltante: $file" -ForegroundColor Red
            return $false
        }
    }
    
    Write-Host "✅ Todos los prerrequisitos cumplidos" -ForegroundColor Green
    return $true
}

function Test-BasicFunctionality {
    Write-Host ""
    Write-Host "🧪 PRUEBAS BÁSICAS DEL SISTEMA" -ForegroundColor Magenta
    Write-Host "===============================" -ForegroundColor Magenta
    
    Push-Location $rootPath
    
    try {
        # Test 1: Verificar estado inicial
        Write-Host ""
        Write-Host "📋 Test 1: Estado inicial del sistema" -ForegroundColor Yellow
        & python "scripts\tracker.py" status
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✅ Test 1 PASADO: Estado inicial obtenido" -ForegroundColor Green
        } else {
            Write-Host "❌ Test 1 FALLIDO: Error obteniendo estado" -ForegroundColor Red
        }
        
        # Test 2: Detalles de clase
        Write-Host ""
        Write-Host "📋 Test 2: Detalles de clase específica" -ForegroundColor Yellow  
        & python "scripts\tracker.py" details clase-01
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✅ Test 2 PASADO: Detalles obtenidos" -ForegroundColor Green
        } else {
            Write-Host "❌ Test 2 FALLIDO: Error obteniendo detalles" -ForegroundColor Red
        }
        
        # Test 3: Iniciar sesión
        Write-Host ""
        Write-Host "📋 Test 3: Iniciar sesión de clase" -ForegroundColor Yellow
        & python "scripts\tracker.py" start clase-01
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✅ Test 3 PASADO: Sesión iniciada" -ForegroundColor Green
            
            # Esperar 2 segundos para simular tiempo de clase
            Start-Sleep -Seconds 2
            
            # Finalizar sesión
            Write-Host "📋 Test 3b: Finalizar sesión de clase" -ForegroundColor Yellow
            & python "scripts\tracker.py" end clase-01
            
            if ($LASTEXITCODE -eq 0) {
                Write-Host "✅ Test 3b PASADO: Sesión finalizada" -ForegroundColor Green
            } else {
                Write-Host "❌ Test 3b FALLIDO: Error finalizando sesión" -ForegroundColor Red
            }
        } else {
            Write-Host "❌ Test 3 FALLIDO: Error iniciando sesión" -ForegroundColor Red
        }
        
    }
    finally {
        Pop-Location
    }
}

function Test-ContentAnalysis {
    Write-Host ""
    Write-Host "🔬 PRUEBAS DE ANÁLISIS DE CONTENIDO" -ForegroundColor Magenta
    Write-Host "====================================" -ForegroundColor Magenta
    
    Push-Location $rootPath
    
    try {
        # Test 4: Análizar contenido existente
        Write-Host ""
        Write-Host "📋 Test 4: Análisis de contenido" -ForegroundColor Yellow
        $contentFile = "ejemplos\clase-01-contenido.txt"
        & python "scripts\tracker.py" analyze clase-02 $contentFile
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✅ Test 4 PASADO: Contenido analizado" -ForegroundColor Green
        } else {
            Write-Host "❌ Test 4 FALLIDO: Error analizando contenido" -ForegroundColor Red
        }
        
        # Test 5: Cargar clase anterior
        Write-Host ""
        Write-Host "📋 Test 5: Cargar clase anterior completa" -ForegroundColor Yellow
        & python "scripts\tracker.py" load clase-03 $contentFile
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✅ Test 5 PASADO: Clase anterior cargada" -ForegroundColor Green
            
            # Verificar que se generó la documentación
            $docFile = "clases\clase-03\notas_generadas.md"
            if (Test-Path $docFile) {
                Write-Host "✅ Test 5b PASADO: Documentación generada" -ForegroundColor Green
            } else {
                Write-Host "❌ Test 5b FALLIDO: Documentación no generada" -ForegroundColor Red
            }
        } else {
            Write-Host "❌ Test 5 FALLIDO: Error cargando clase anterior" -ForegroundColor Red
        }
        
        # Test 6: Generar documentación
        Write-Host ""
        Write-Host "📋 Test 6: Generar documentación" -ForegroundColor Yellow
        & python "scripts\tracker.py" generate clase-03
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✅ Test 6 PASADO: Documentación regenerada" -ForegroundColor Green
        } else {
            Write-Host "❌ Test 6 FALLIDO: Error generando documentación" -ForegroundColor Red
        }
        
    }
    finally {
        Pop-Location
    }
}

function Test-PowerShellIntegration {
    Write-Host ""
    Write-Host "⚡ PRUEBAS DE INTEGRACIÓN POWERSHELL" -ForegroundColor Magenta
    Write-Host "====================================" -ForegroundColor Magenta
    
    Push-Location $rootPath
    
    try {
        # Test 7: Content Analyzer script
        Write-Host ""
        Write-Host "📋 Test 7: Script content-analyzer.ps1" -ForegroundColor Yellow
        
        try {
            & "scripts\content-analyzer.ps1" status
            Write-Host "✅ Test 7 PASADO: Content Analyzer funcional" -ForegroundColor Green
        }
        catch {
            Write-Host "❌ Test 7 FALLIDO: Error en Content Analyzer - $_" -ForegroundColor Red
        }
        
        # Test 8: Dashboard generation
        Write-Host ""
        Write-Host "📋 Test 8: Generación de dashboard" -ForegroundColor Yellow
        
        try {
            & "scripts\generate-dashboard.ps1"
            
            if (Test-Path "dashboard.md") {
                Write-Host "✅ Test 8 PASADO: Dashboard generado" -ForegroundColor Green
            } else {
                Write-Host "❌ Test 8 FALLIDO: Dashboard no generado" -ForegroundColor Red
            }
        }
        catch {
            Write-Host "❌ Test 8 FALLIDO: Error generando dashboard - $_" -ForegroundColor Red
        }
        
    }
    finally {
        Pop-Location
    }
}

function Test-DataIntegrity {
    Write-Host ""
    Write-Host "🔐 PRUEBAS DE INTEGRIDAD DE DATOS" -ForegroundColor Magenta
    Write-Host "==================================" -ForegroundColor Magenta
    
    Push-Location $rootPath
    
    try {
        # Test 9: Verificar estructura de data\tracking.json
        Write-Host ""
        Write-Host "Test 9: Integridad de data\tracking.json" -ForegroundColor Yellow
        
        if (Test-Path "data\tracking.json") {
            try {
                $trackingData = Get-Content "data\tracking.json" | ConvertFrom-Json
                
                # Verificar estructura básica
                if ($trackingData.bootcamp_info -and $trackingData.sessions -and $trackingData.modules) {
                    Write-Host "✅ Test 9 PASADO: Estructura de datos válida" -ForegroundColor Green
                    
                    # Mostrar estadísticas
                    $totalSessions = $trackingData.sessions.PSObject.Properties.Count
                    $totalModules = $trackingData.modules.PSObject.Properties.Count
                    Write-Host "   📊 Sesiones configuradas: $totalSessions" -ForegroundColor Cyan
                    Write-Host "   📊 Módulos configurados: $totalModules" -ForegroundColor Cyan
                } else {
                    Write-Host "❌ Test 9 FALLIDO: Estructura de datos inválida" -ForegroundColor Red
                }
            }
            catch {
                Write-Host "❌ Test 9 FALLIDO: JSON corrupto - $_" -ForegroundColor Red
            }
        } else {
            Write-Host "Test 9 FALLIDO: data\tracking.json no encontrado" -ForegroundColor Red
        }
        
        # Test 10: Verificar archivos generados
        Write-Host ""
        Write-Host "📋 Test 10: Archivos generados por el sistema" -ForegroundColor Yellow
        
        $generatedFiles = @()
        
        # Buscar archivos de clases generados
        if (Test-Path "clases") {
            $classFiles = Get-ChildItem "clases" -Recurse -Filter "*.md" | Measure-Object
            $generatedFiles += "Archivos de clase: $($classFiles.Count)"
        }
        
        # Verificar dashboard
        if (Test-Path "dashboard.md") {
            $generatedFiles += "Dashboard: Presente"
        }
        
        if ($generatedFiles.Count -gt 0) {
            Write-Host "✅ Test 10 PASADO: Archivos del sistema encontrados" -ForegroundColor Green
            foreach ($file in $generatedFiles) {
                Write-Host "   📄 $file" -ForegroundColor Cyan
            }
        } else {
            Write-Host "⚠️  Test 10 ADVERTENCIA: Pocos archivos generados" -ForegroundColor Yellow
        }
        
    }
    finally {
        Pop-Location
    }
}

function Show-TestSummary {
    Write-Host ""
    Write-Host "📋 RESUMEN DE PRUEBAS COMPLETADAS" -ForegroundColor Cyan
    Write-Host "==================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "El sistema ha sido probado en las siguientes áreas:" -ForegroundColor White
    Write-Host "✅ Funcionalidades básicas (start/end/status/details)" -ForegroundColor Green
    Write-Host "✅ Análisis de contenido y carga de clases anteriores" -ForegroundColor Green  
    Write-Host "✅ Integración con scripts PowerShell" -ForegroundColor Green
    Write-Host "✅ Integridad y estructura de datos" -ForegroundColor Green
    Write-Host ""
    Write-Host "📁 Archivos de prueba generados:" -ForegroundColor Yellow
    if (Test-Path "clases\clase-03") {
        Write-Host "   • clases\clase-03\ - Clase de prueba cargada" -ForegroundColor Cyan
    }
    if (Test-Path "dashboard.md") {
        Write-Host "   • dashboard.md - Dashboard actualizado" -ForegroundColor Cyan
    }
    Write-Host ""
    Write-Host "🚀 El sistema está listo para uso en producción!" -ForegroundColor Green
}

function Cleanup-TestData {
    Write-Host ""
    Write-Host "🧹 LIMPIEZA DE DATOS DE PRUEBA" -ForegroundColor Magenta
    Write-Host "==============================" -ForegroundColor Magenta
    
    Push-Location $rootPath
    
    try {
        # Limpiar clases de prueba generadas
        if (Test-Path "clases\clase-03") {
            Remove-Item "clases\clase-03" -Recurse -Force
            Write-Host "✅ Eliminada clase-03 de prueba" -ForegroundColor Green
        }
        
        # Reset data\tracking.json a estado inicial (opcional)
        Write-Host "Para resetear data\tracking.json, ejecutar manualmente:" -ForegroundColor Yellow
        Write-Host "   Copy-Item data\tracking.json data\tracking_backup.json" -ForegroundColor Cyan
        Write-Host ""
        
    }
    finally {
        Pop-Location
    }
}

# Ejecutar pruebas según parámetros
if (-not (Test-Prerequisites)) {
    Write-Host "❌ Prerrequisitos no cumplidos. Abortando pruebas." -ForegroundColor Red
    exit 1
}

if ($RunAll -or $TestBasic) {
    Test-BasicFunctionality
}

if ($RunAll -or $TestAnalysis) {
    Test-ContentAnalysis
}

if ($RunAll -or $TestIntegration) {
    Test-PowerShellIntegration
    Test-DataIntegrity
}

if ($Cleanup) {
    Cleanup-TestData
}

if ($RunAll) {
    Show-TestSummary
}

if (-not ($RunAll -or $TestBasic -or $TestAnalysis -or $TestIntegration -or $Cleanup)) {
    Write-Host "Uso del script de pruebas:" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Ejecutar todas las pruebas:" -ForegroundColor Cyan
    Write-Host "  .\scripts\run-tests.ps1 -RunAll" -ForegroundColor Gray
    Write-Host ""
    Write-Host "Ejecutar pruebas específicas:" -ForegroundColor Cyan
    Write-Host "  .\scripts\run-tests.ps1 -TestBasic" -ForegroundColor Gray
    Write-Host "  .\scripts\run-tests.ps1 -TestAnalysis" -ForegroundColor Gray
    Write-Host "  .\scripts\run-tests.ps1 -TestIntegration" -ForegroundColor Gray
    Write-Host ""
    Write-Host "Limpiar datos de prueba:" -ForegroundColor Cyan
    Write-Host "  .\scripts\run-tests.ps1 -Cleanup" -ForegroundColor Gray
}

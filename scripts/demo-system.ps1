# Demo del Sistema Bootcamp AWS
# Este script demuestra todas las funcionalidades principales

param(
    [Parameter(Mandatory=$false)]
    [switch]$Interactive,
    
    [Parameter(Mandatory=$false)]
    [switch]$AutoRun
)

$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
$rootPath = Split-Path -Parent $scriptPath

Write-Host "🎯 DEMOSTRACIÓN DEL SISTEMA BOOTCAMP AWS" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host ""

function Wait-ForUser {
    if ($Interactive) {
        Write-Host ""
        Write-Host "Presiona Enter para continuar..." -ForegroundColor DarkGray
        Read-Host
        Write-Host ""
    } else {
        Start-Sleep -Seconds 2
    }
}

function Demo-BasicUsage {
    Write-Host "📋 DEMOSTRACIÓN: Uso Básico del Sistema" -ForegroundColor Magenta
    Write-Host "=======================================" -ForegroundColor Magenta
    
    Push-Location $rootPath
    
    Write-Host ""
    Write-Host "➤ Consultando estado inicial del bootcamp..." -ForegroundColor Yellow
    & python "scripts\tracker.py" status
    
    Wait-ForUser
    
    Write-Host "➤ Consultando detalles de clase específica..." -ForegroundColor Yellow
    & python "scripts\tracker.py" details clase-01
    
    Wait-ForUser
    
    Write-Host "➤ Iniciando sesión de estudio..." -ForegroundColor Yellow
    & python "scripts\tracker.py" start clase-01
    
    Write-Host "   [Simulando 3 segundos de estudio...]" -ForegroundColor DarkGray
    Start-Sleep -Seconds 3
    
    Write-Host "➤ Finalizando sesión de estudio..." -ForegroundColor Yellow  
    & python "scripts\tracker.py" end clase-01
    
    Pop-Location
    Wait-ForUser
}

function Demo-ContentAnalysis {
    Write-Host "🔬 DEMOSTRACIÓN: Análisis de Contenido" -ForegroundColor Magenta
    Write-Host "======================================" -ForegroundColor Magenta
    
    Push-Location $rootPath
    
    Write-Host ""
    Write-Host "➤ Analizando contenido de ejemplo..." -ForegroundColor Yellow
    Write-Host "   Archivo: ejemplos\clase-01-contenido.txt" -ForegroundColor Cyan
    & python "scripts\tracker.py" analyze clase-02 "ejemplos\clase-01-contenido.txt"
    
    Wait-ForUser
    
    Write-Host "➤ Cargando clase anterior completa..." -ForegroundColor Yellow
    Write-Host "   Esto generará documentación automática" -ForegroundColor Cyan
    & python "scripts\tracker.py" load clase-04 "ejemplos\clase-01-contenido.txt"
    
    Wait-ForUser
    
    Write-Host "➤ Verificando documentación generada..." -ForegroundColor Yellow
    $docFile = "clases\clase-04\notas_generadas.md"
    if (Test-Path $docFile) {
        Write-Host "   ✅ Documentación creada: $docFile" -ForegroundColor Green
        Write-Host ""
        Write-Host "   📄 Primeras líneas del archivo generado:" -ForegroundColor Cyan
        Get-Content $docFile -Head 10 | ForEach-Object { Write-Host "      $_" -ForegroundColor Gray }
    } else {
        Write-Host "   ❌ Error: Documentación no generada" -ForegroundColor Red
    }
    
    Pop-Location
    Wait-ForUser
}

function Demo-PowerShellIntegration {
    Write-Host "⚡ DEMOSTRACIÓN: Integración PowerShell" -ForegroundColor Magenta
    Write-Host "=======================================" -ForegroundColor Magenta
    
    Push-Location $rootPath
    
    Write-Host ""
    Write-Host "➤ Usando content-analyzer.ps1..." -ForegroundColor Yellow
    
    try {
        & "scripts\content-analyzer.ps1" status
        Write-Host "   ✅ Script PowerShell funcionando correctamente" -ForegroundColor Green
    }
    catch {
        Write-Host "   ❌ Error ejecutando script PowerShell: $_" -ForegroundColor Red
    }
    
    Wait-ForUser
    
    Write-Host "➤ Generando dashboard actualizado..." -ForegroundColor Yellow
    
    try {
        & "scripts\generate-dashboard.ps1"
        
        if (Test-Path "dashboard.md") {
            Write-Host "   ✅ Dashboard actualizado: dashboard.md" -ForegroundColor Green
            Write-Host ""
            Write-Host "   📊 Vista previa del dashboard:" -ForegroundColor Cyan
            Get-Content "dashboard.md" -Head 15 | ForEach-Object { Write-Host "      $_" -ForegroundColor Gray }
        }
    }
    catch {
        Write-Host "   ❌ Error generando dashboard: $_" -ForegroundColor Red
    }
    
    Pop-Location
    Wait-ForUser
}

function Demo-DataPersistence {
    Write-Host "💾 DEMOSTRACIÓN: Persistencia de Datos" -ForegroundColor Magenta
    Write-Host "======================================" -ForegroundColor Magenta
    
    Push-Location $rootPath
    
    Write-Host ""
    Write-Host "➤ Mostrando estructura de tracking.json..." -ForegroundColor Yellow
    
    if (Test-Path "tracking.json") {
        try {
            $data = Get-Content "tracking.json" | ConvertFrom-Json
            
            Write-Host "   📊 Información del bootcamp:" -ForegroundColor Cyan
            Write-Host "      Fecha inicio: $($data.bootcamp_info.start_date)" -ForegroundColor Gray
            Write-Host "      Total clases: $($data.bootcamp_info.total_classes)" -ForegroundColor Gray
            Write-Host "      Horas completadas: $($data.bootcamp_info.total_hours_completed)" -ForegroundColor Gray
            
            Write-Host ""
            Write-Host "   📚 Sesiones configuradas:" -ForegroundColor Cyan
            $sessionCount = 0
            $data.sessions.PSObject.Properties | ForEach-Object {
                $sessionCount++
                if ($sessionCount -le 3) {  # Mostrar solo las primeras 3
                    Write-Host "      $($_.Name): $($_.Value.title)" -ForegroundColor Gray
                }
            }
            if ($sessionCount -gt 3) {
                Write-Host "      ... y $(($sessionCount - 3)) más" -ForegroundColor Gray
            }
            
            Write-Host ""
            Write-Host "   🏗️ Módulos configurados:" -ForegroundColor Cyan
            $data.modules.PSObject.Properties | ForEach-Object {
                $percentage = [math]::Round($_.Value.completion_percentage, 1)
                Write-Host "      $($_.Name): $percentage% completado" -ForegroundColor Gray
            }
            
        }
        catch {
            Write-Host "   ❌ Error leyendo tracking.json: $_" -ForegroundColor Red
        }
    }
    
    Pop-Location
    Wait-ForUser
}

function Demo-FileStructure {
    Write-Host "📁 DEMOSTRACIÓN: Estructura del Repositorio" -ForegroundColor Magenta
    Write-Host "===========================================" -ForegroundColor Magenta
    
    Push-Location $rootPath
    
    Write-Host ""
    Write-Host "➤ Estructura de archivos generada:" -ForegroundColor Yellow
    
    # Mostrar estructura tipo tree
    function Show-Tree {
        param($Path, $Prefix = "", $IsLast = $true)
        
        $items = Get-ChildItem $Path | Sort-Object Name
        for ($i = 0; $i -lt $items.Count; $i++) {
            $item = $items[$i]
            $isLastItem = ($i -eq ($items.Count - 1))
            $connector = if ($isLastItem) { "└── " } else { "├── " }
            $newPrefix = if ($isLastItem) { "    " } else { "│   " }
            
            if ($item.PSIsContainer) {
                Write-Host "$Prefix$connector$($item.Name)/" -ForegroundColor Cyan
                if ($item.Name -in @("clases", "scripts", "recursos", "ejemplos")) {
                    Show-Tree $item.FullName "$Prefix$newPrefix" $isLastItem
                }
            } else {
                $color = switch ($item.Extension) {
                    ".md" { "Green" }
                    ".json" { "Yellow" }
                    ".py" { "Blue" }
                    ".ps1" { "Magenta" }
                    ".txt" { "Gray" }
                    default { "White" }
                }
                Write-Host "$Prefix$connector$($item.Name)" -ForegroundColor $color
            }
        }
    }
    
    Write-Host "bootcamp-aws/" -ForegroundColor Cyan
    Show-Tree $rootPath
    
    Pop-Location
    Wait-ForUser
}

function Show-DemoSummary {
    Write-Host "📋 RESUMEN DE LA DEMOSTRACIÓN" -ForegroundColor Cyan
    Write-Host "==============================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Has visto en acción:" -ForegroundColor White
    Write-Host "✅ Seguimiento básico de sesiones (start/end/status)" -ForegroundColor Green
    Write-Host "✅ Análisis automático de contenido" -ForegroundColor Green
    Write-Host "✅ Carga de clases anteriores" -ForegroundColor Green
    Write-Host "✅ Generación automática de documentación" -ForegroundColor Green
    Write-Host "✅ Dashboard dinámico de progreso" -ForegroundColor Green
    Write-Host "✅ Persistencia de datos en JSON" -ForegroundColor Green
    Write-Host "✅ Integración PowerShell/Python" -ForegroundColor Green
    Write-Host ""
    Write-Host "🎯 Archivos de demostración generados:" -ForegroundColor Yellow
    if (Test-Path "clases\clase-04") {
        Write-Host "   • clases\clase-04\ - Clase cargada automáticamente" -ForegroundColor Cyan
    }
    if (Test-Path "dashboard.md") {
        Write-Host "   • dashboard.md - Dashboard actualizado" -ForegroundColor Cyan
    }
    Write-Host ""
    Write-Host "🚀 El sistema está completamente funcional y listo para usar!" -ForegroundColor Green
    Write-Host ""
    Write-Host "📖 Próximos pasos:" -ForegroundColor Yellow
    Write-Host "   1. Ejecutar: .\scripts\run-tests.ps1 -RunAll" -ForegroundColor Gray
    Write-Host "   2. Revisar: dashboard.md para ver el progreso" -ForegroundColor Gray
    Write-Host "   3. Comenzar: a documentar tus clases reales" -ForegroundColor Gray
}

# Ejecutar demostración
if ($Interactive) {
    Write-Host "🎪 Modo Interactivo - Presiona Enter entre cada paso" -ForegroundColor Green
} else {
    Write-Host "🤖 Modo Automático - Demostración continua" -ForegroundColor Green
}

Wait-ForUser

Demo-BasicUsage
Demo-ContentAnalysis
Demo-PowerShellIntegration
Demo-DataPersistence
Demo-FileStructure
Show-DemoSummary

Write-Host ""
Write-Host "¡Demostración completada!" -ForegroundColor Green

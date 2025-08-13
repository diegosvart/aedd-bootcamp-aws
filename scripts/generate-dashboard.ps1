# Script para generar dashboard actualizado
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
$rootPath = Split-Path -Parent $scriptPath
$trackingFile = Join-Path $rootPath "tracking.json"
$dashboardFile = Join-Path $rootPath "dashboard.md"

function Get-TrackingData {
    if (Test-Path $trackingFile) {
        return Get-Content $trackingFile | ConvertFrom-Json
    }
    return $null
}

function Generate-Dashboard {
    $data = Get-TrackingData
    $now = Get-Date
    
    $dashboard = @()
    $dashboard += "# Dashboard del Bootcamp AWS"
    $dashboard += ""
    $dashboard += "*Auto-generado el: $($now.ToString('dd/MM/yyyy HH:mm'))*"
    $dashboard += ""
    
    # Resumen ejecutivo
    $totalCompleted = ($data.sessions.PSObject.Properties | Where-Object { $_.Value.status -eq "completed" }).Count
    $totalSessions = $data.sessions.PSObject.Properties.Count
    $totalHours = ($data.sessions.PSObject.Properties | ForEach-Object { $_.Value.duration_minutes } | Measure-Object -Sum).Sum / 60
    $modulesCompleted = ($data.modules.PSObject.Properties | Where-Object { $_.Value.completion_percentage -eq 100 }).Count
    $avgTime = if ($totalCompleted -gt 0) { $totalHours / $totalCompleted } else { 0 }
    
    $dashboard += "## Resumen Ejecutivo"
    $dashboard += ""
    $dashboard += "| Métrica | Valor |"
    $dashboard += "|---------|-------|"
    $dashboard += "| Clases Completadas | $totalCompleted/$totalSessions ($([math]::Round(($totalCompleted/$totalSessions)*100, 1))%) |"
    $dashboard += "| Horas de Estudio | $([math]::Round($totalHours, 1))h |"
    $dashboard += "| Módulos Terminados | $modulesCompleted/5 |"
    $dashboard += "| Tiempo Promedio por Clase | $([math]::Round($avgTime, 1))h |"
    $dashboard += ""
    
    # Progreso por módulos
    $dashboard += "## Progreso por Módulos"
    $dashboard += ""
    
    $moduleClasses = @{
        "Fundamentos" = @("clase-01", "clase-02")
        "Computacion" = @("clase-03", "clase-04")
        "Almacenamiento" = @("clase-05", "clase-06")
        "Redes" = @("clase-07", "clase-08")
        "Monitoreo" = @("clase-09", "clase-10")
    }
    
    foreach ($module in $data.modules.PSObject.Properties) {
        $percentage = [math]::Round($module.Value.completion_percentage, 0)
        $dashboard += "### Módulo: $($module.Name) ($percentage%)"
        $dashboard += "```"
        
        $classes = $moduleClasses[$module.Name]
        foreach ($classId in $classes) {
            if ($data.sessions.$classId) {
                $session = $data.sessions.$classId
                $progress = [math]::Round($session.completion_percentage, 0)
                $bar = "█" * ($progress / 10) + "░" * (10 - ($progress / 10))
                $dashboard += "$classId`: [$bar] $progress% - $($session.title)"
            }
        }
        $dashboard += "```"
        $dashboard += ""
    }
    
    # Próximas actividades
    $pending = $data.sessions.PSObject.Properties | Where-Object { $_.Value.status -eq "pending" } | Select-Object -First 3
    if ($pending) {
        $dashboard += "## Próximas Actividades"
        $dashboard += ""
        $counter = 1
        foreach ($class in $pending) {
            $session = $class.Value
            $pendingTopics = $session.topics_pending.Count
            $dashboard += "$counter. **$($class.Name)** - $($session.title)"
            $dashboard += "   - Estado: $($session.status)"
            $dashboard += "   - Temas: $pendingTopics pendientes"
            $dashboard += "   - Laboratorios: $($session.labs_completed.Count) completados"
            $dashboard += ""
            $counter++
        }
    }
    
    # Estadísticas de tiempo
    $dashboard += "## Estadísticas de Tiempo"
    $dashboard += ""
    $dashboard += "| Módulo | Tiempo Invertido | Promedio por Clase |"
    $dashboard += "|--------|------------------|-------------------|"
    
    foreach ($module in $data.modules.PSObject.Properties) {
        $moduleTime = [math]::Round($module.Value.total_hours, 1)
        $avgPerClass = if ($module.Value.completed_classes -gt 0) { 
            [math]::Round($module.Value.total_hours / $module.Value.completed_classes, 1) 
        } else { 0 }
        $dashboard += "| $($module.Name) | $($moduleTime)h | $($avgPerClass)h |"
    }
    
    $dashboard += ""
    
    # Comandos rápidos
    $dashboard += "## Comandos Rápidos"
    $dashboard += ""
    $dashboard += "Para iniciar seguimiento de una clase:"
    $dashboard += "``````powershell"
    $dashboard += ".\scripts\tracker.ps1 start clase-01"
    $dashboard += "``````"
    $dashboard += ""
    $dashboard += "Para finalizar una clase:"
    $dashboard += "``````powershell"
    $dashboard += ".\scripts\tracker.ps1 end clase-01"
    $dashboard += "``````"
    $dashboard += ""
    $dashboard += "Para ver estado actual:"
    $dashboard += "``````powershell"
    $dashboard += ".\scripts\tracker.ps1 status"
    $dashboard += "``````"
    $dashboard += ""
    $dashboard += "---"
    $dashboard += "*Para actualizar este dashboard, ejecuta: ``.\scripts\generate-dashboard.ps1``*"
    
    # Guardar dashboard
    $dashboard -join "`n" | Set-Content $dashboardFile -Encoding UTF8
    Write-Host "Dashboard actualizado: $dashboardFile" -ForegroundColor Green
}

Generate-Dashboard

# Bootcamp AWS Tracker - PowerShell Script
param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("start", "end", "status", "details", "update")]
    [string]$Command,
    
    [Parameter(Mandatory=$false)]
    [string]$ClassId,
    
    [Parameter(Mandatory=$false)]
    [string]$Topic
)

$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
$rootPath = Split-Path -Parent $scriptPath
$trackingFile = Join-Path $rootPath "data\tracking.json"

function Get-TrackingData {
    if (Test-Path $trackingFile) {
        return Get-Content $trackingFile | ConvertFrom-Json
    }
    return $null
}

function Save-TrackingData {
    param($data)
    $data | ConvertTo-Json -Depth 10 | Set-Content $trackingFile -Encoding UTF8
}

function Start-Session {
    param($classId)
    
    $data = Get-TrackingData
    if (-not $data.sessions.$classId) {
        Write-Host "Clase $classId no encontrada" -ForegroundColor Red
        return
    }
    
    $now = Get-Date
    $data.sessions.$classId.status = "in_progress"
    $data.sessions.$classId.start_time = $now.ToString("yyyy-MM-ddTHH:mm:ss")
    
    if (-not $data.sessions.$classId.created_date) {
        $data.sessions.$classId.created_date = $now.ToString("yyyy-MM-dd")
    }
    
    Save-TrackingData $data
    Write-Host "Sesión $classId iniciada a las $($now.ToString('HH:mm:ss'))" -ForegroundColor Green
}

function End-Session {
    param($classId)
    
    $data = Get-TrackingData
    if (-not $data.sessions.$classId) {
        Write-Host "Clase $classId no encontrada" -ForegroundColor Red
        return
    }
    
    $session = $data.sessions.$classId
    $now = Get-Date
    
    if ($session.start_time) {
        $start = [DateTime]::Parse($session.start_time)
        $duration = ($now - $start).TotalMinutes
        $session.duration_minutes += $duration
    }
    
    $session.end_time = $now.ToString("yyyy-MM-ddTHH:mm:ss")
    $session.status = "completed"
    $session.completion_percentage = 100
    
    # Actualizar estadísticas del módulo
    $module = $session.module
    if ($data.modules.$module) {
        $data.modules.$module.completed_classes += 1
        $data.modules.$module.total_hours += $session.duration_minutes / 60
        $total = $data.modules.$module.total_classes
        $completed = $data.modules.$module.completed_classes
        $data.modules.$module.completion_percentage = ($completed / $total) * 100
    }
    
    Save-TrackingData $data
    Write-Host "Sesión $classId completada. Duración: $([math]::Round($duration, 1)) minutos" -ForegroundColor Green
}

function Get-StatusReport {
    $data = Get-TrackingData
    $now = Get-Date
    
    Write-Host "# Reporte de Estado del Bootcamp AWS" -ForegroundColor Cyan
    Write-Host "Fecha: $($now.ToString('yyyy-MM-dd'))" -ForegroundColor Gray
    Write-Host ""
    
    # Resumen general
    $totalCompleted = ($data.sessions.PSObject.Properties | Where-Object { $_.Value.status -eq "completed" }).Count
    $totalSessions = $data.sessions.PSObject.Properties.Count
    $totalHours = ($data.sessions.PSObject.Properties | ForEach-Object { $_.Value.duration_minutes } | Measure-Object -Sum).Sum / 60
    
    Write-Host "## Resumen General" -ForegroundColor Yellow
    Write-Host "- Clases completadas: $totalCompleted/$totalSessions"
    Write-Host "- Horas de estudio: $([math]::Round($totalHours, 1))"
    Write-Host "- Progreso general: $([math]::Round(($totalCompleted/$totalSessions)*100, 1))%"
    Write-Host ""
    
    # Estado por módulos
    Write-Host "## Estado por Módulos" -ForegroundColor Yellow
    foreach ($module in $data.modules.PSObject.Properties) {
        Write-Host "### $($module.Name)" -ForegroundColor Magenta
        Write-Host "- Completado: $([math]::Round($module.Value.completion_percentage, 1))%"
        Write-Host "- Clases: $($module.Value.completed_classes)/$($module.Value.total_classes)"
        Write-Host "- Horas: $([math]::Round($module.Value.total_hours, 1))"
        Write-Host ""
    }
    
    # Próximas clases
    $pending = $data.sessions.PSObject.Properties | Where-Object { $_.Value.status -eq "pending" } | Select-Object -First 3
    if ($pending) {
        Write-Host "## Próximas Clases" -ForegroundColor Yellow
        foreach ($class in $pending) {
            Write-Host "- $($class.Name): $($class.Value.title)"
        }
    }
}

function Get-SessionDetails {
    param($classId)
    
    $data = Get-TrackingData
    if (-not $data.sessions.$classId) {
        Write-Host "Clase $classId no encontrada" -ForegroundColor Red
        return
    }
    
    $session = $data.sessions.$classId
    
    Write-Host "# Detalles de $classId" -ForegroundColor Cyan
    Write-Host "Título: $($session.title)" -ForegroundColor White
    Write-Host "Módulo: $($session.module)" -ForegroundColor White
    Write-Host "Estado: $($session.status)" -ForegroundColor White
    Write-Host "Progreso: $([math]::Round($session.completion_percentage, 1))%" -ForegroundColor White
    Write-Host "Duración: $([math]::Round($session.duration_minutes, 1)) minutos" -ForegroundColor White
    
    if ($session.created_date) {
        Write-Host "Fecha creación: $($session.created_date)" -ForegroundColor White
    }
    
    Write-Host ""
    Write-Host "## Temas Completados" -ForegroundColor Green
    foreach ($topic in $session.topics_completed) {
        Write-Host "- [x] $topic" -ForegroundColor Green
    }
    
    Write-Host ""
    Write-Host "## Temas Pendientes" -ForegroundColor Red
    foreach ($topic in $session.topics_pending) {
        Write-Host "- [ ] $topic" -ForegroundColor Red
    }
}

# Ejecutar comando
switch ($Command) {
    "start" { 
        if (-not $ClassId) { 
            Write-Host "Se requiere ClassId para el comando start" -ForegroundColor Red 
        } else { 
            Start-Session $ClassId 
        }
    }
    "end" { 
        if (-not $ClassId) { 
            Write-Host "Se requiere ClassId para el comando end" -ForegroundColor Red 
        } else { 
            End-Session $ClassId 
        }
    }
    "status" { Get-StatusReport }
    "details" { 
        if (-not $ClassId) { 
            Write-Host "Se requiere ClassId para el comando details" -ForegroundColor Red 
        } else { 
            Get-SessionDetails $ClassId 
        }
    }
}

Write-Host ""
Write-Host "Comandos disponibles:" -ForegroundColor Gray
Write-Host "  .\scripts\tracker.ps1 start clase-01" -ForegroundColor Gray
Write-Host "  .\scripts\tracker.ps1 end clase-01" -ForegroundColor Gray  
Write-Host "  .\scripts\tracker.ps1 status" -ForegroundColor Gray
Write-Host "  .\scripts\tracker.ps1 details clase-01" -ForegroundColor Gray

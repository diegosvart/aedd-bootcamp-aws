# Bootcamp AWS Content Analyzer - PowerShell Script
param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("start", "end", "status", "details", "analyze", "load", "generate", "analyze-topic", "suggest-class")]
    [string]$Command,
    
    [Parameter(Mandatory=$false)]
    [string]$ClassId,
    
    [Parameter(Mandatory=$false)]
    [string]$FilePath,
    
    [Parameter(Mandatory=$false)]
    [string]$Topic
)

$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
$rootPath = Split-Path -Parent $scriptPath

function Invoke-PythonTracker {
    param($arguments)
    
    $pythonScript = Join-Path $scriptPath "tracker.py"
    
    # Cambiar al directorio raíz para que los paths relativos funcionen
    Push-Location $rootPath
    
    try {
        & python $pythonScript @arguments
    }
    catch {
        Write-Host "Error ejecutando tracker.py: $_" -ForegroundColor Red
        Write-Host "Asegúrate de tener Python instalado y en el PATH" -ForegroundColor Yellow
    }
    finally {
        Pop-Location
    }
}

function Show-Help {
    Write-Host "Bootcamp AWS Content Analyzer" -ForegroundColor Cyan
    Write-Host "=============================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Comandos disponibles:" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Gestión de sesiones:" -ForegroundColor Green
    Write-Host "  .\scripts\content-analyzer.ps1 start clase-01" -ForegroundColor Gray
    Write-Host "  .\scripts\content-analyzer.ps1 end clase-01" -ForegroundColor Gray
    Write-Host "  .\scripts\content-analyzer.ps1 status" -ForegroundColor Gray
    Write-Host "  .\scripts\content-analyzer.ps1 details clase-01" -ForegroundColor Gray
    Write-Host ""
    Write-Host "Análisis de contenido:" -ForegroundColor Green
    Write-Host "  .\scripts\content-analyzer.ps1 analyze clase-01 'ruta\archivo.txt'" -ForegroundColor Gray
    Write-Host "  .\scripts\content-analyzer.ps1 load clase-01 'ruta\archivo.txt'" -ForegroundColor Gray
    Write-Host "  .\scripts\content-analyzer.ps1 generate clase-01" -ForegroundColor Gray
    Write-Host ""
    Write-Host "Análisis inteligente de temas:" -ForegroundColor Green
    Write-Host "  .\scripts\content-analyzer.ps1 analyze-topic 'arquitecturas basicas'" -ForegroundColor Gray
    Write-Host "  .\scripts\content-analyzer.ps1 suggest-class 'seguridad en EC2'" -ForegroundColor Gray
    Write-Host "  .\scripts\content-analyzer.ps1 load clase-01 'ruta\archivo.txt'" -ForegroundColor Gray
    Write-Host "  .\scripts\content-analyzer.ps1 generate clase-01" -ForegroundColor Gray
    Write-Host ""
    Write-Host "Ejemplos de uso:" -ForegroundColor Yellow
    Write-Host "  # Cargar clase anterior desde PDF convertido a texto" -ForegroundColor Magenta
    Write-Host "  .\scripts\content-analyzer.ps1 load clase-01 'C:\docs\clase1.txt'" -ForegroundColor Gray
    Write-Host ""
    Write-Host "  # Analizar contenido específico" -ForegroundColor Magenta
    Write-Host "  .\scripts\content-analyzer.ps1 analyze clase-02 'C:\docs\notas.md'" -ForegroundColor Gray
    Write-Host ""
    Write-Host "  # Generar documentación basada en análisis previo" -ForegroundColor Magenta
    Write-Host "  .\scripts\content-analyzer.ps1 generate clase-01" -ForegroundColor Gray
}

# Validar parámetros según el comando
switch ($Command) {
    "start" { 
        if (-not $ClassId) { 
            Write-Host "Se requiere ClassId para el comando start" -ForegroundColor Red 
            Show-Help
            return
        } 
        Invoke-PythonTracker @("start", $ClassId)
    }
    "end" { 
        if (-not $ClassId) { 
            Write-Host "Se requiere ClassId para el comando end" -ForegroundColor Red 
            Show-Help
            return
        } 
        Invoke-PythonTracker @("end", $ClassId)
    }
    "status" { 
        Invoke-PythonTracker @("status")
    }
    "details" { 
        if (-not $ClassId) { 
            Write-Host "Se requiere ClassId para el comando details" -ForegroundColor Red 
            Show-Help
            return
        } 
        Invoke-PythonTracker @("details", $ClassId)
    }
    "analyze" {
        if (-not $ClassId -or -not $FilePath) {
            Write-Host "Se requiere ClassId y FilePath para el comando analyze" -ForegroundColor Red
            Show-Help
            return
        }
        if (-not (Test-Path $FilePath)) {
            Write-Host "El archivo especificado no existe: $FilePath" -ForegroundColor Red
            return
        }
        Write-Host "Analizando contenido de $FilePath para $ClassId..." -ForegroundColor Yellow
        Invoke-PythonTracker @("analyze", $ClassId, $FilePath)
    }
    "load" {
        if (-not $ClassId -or -not $FilePath) {
            Write-Host "Se requiere ClassId y FilePath para el comando load" -ForegroundColor Red
            Show-Help
            return
        }
        if (-not (Test-Path $FilePath)) {
            Write-Host "El archivo especificado no existe: $FilePath" -ForegroundColor Red
            return
        }
        Write-Host "Cargando clase anterior desde $FilePath..." -ForegroundColor Yellow
        if ($Topic) {
            # Incluir el tema en el análisis
            Invoke-PythonTracker @("load", $ClassId, $FilePath, $Topic)
        } else {
            Invoke-PythonTracker @("load", $ClassId, $FilePath)
        }
    }
    "generate" {
        if (-not $ClassId) {
            Write-Host "Se requiere ClassId para el comando generate" -ForegroundColor Red
            Show-Help
            return
        }
        Write-Host "Generando documentación para $ClassId..." -ForegroundColor Yellow
        Invoke-PythonTracker @("generate", $ClassId)
    }
    "analyze-topic" {
        if (-not $ClassId) {
            Write-Host "Se requiere Topic (como ClassId) para el comando analyze-topic" -ForegroundColor Red
            Show-Help
            return
        }
        Write-Host "Analizando tema: $ClassId" -ForegroundColor Yellow
        # El ClassId en este caso contiene el tema
        Invoke-PythonTracker @("analyze-topic", $ClassId)
    }
    "suggest-class" {
        if (-not $ClassId) {
            Write-Host "Se requiere Topic (como ClassId) para el comando suggest-class" -ForegroundColor Red
            Show-Help
            return
        }
        # El ClassId en este caso contiene el tema
        Invoke-PythonTracker @("suggest-class", $ClassId)
    }
    default {
        Show-Help
    }
}

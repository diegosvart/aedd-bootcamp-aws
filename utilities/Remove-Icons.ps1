# Script PowerShell para remover iconos/emojis de archivos de código
# Utilidad para limpiar código que contiene emojis decorativos

param(
    [Parameter(Mandatory=$false)]
    [string]$FilePath,
    
    [Parameter(Mandatory=$false)]
    [string]$DirectoryPath,
    
    [Parameter(Mandatory=$false)]
    [string]$OutputPath,
    
    [switch]$InPlace,
    
    [switch]$NoBackup,
    
    [switch]$Preview,
    
    [switch]$Recursive,
    
    [Parameter(Mandatory=$false)]
    [string[]]$FilePatterns = @("*.py", "*.js", "*.ts", "*.md", "*.txt", "*.ps1")
)

function Remove-EmojiIcons {
    param([string]$Text)
    
    # Lista de iconos comunes a remover
    $commonIcons = @(
        '📊', '📚', '🔬', '📄', '📁', '✅', '❌', '🎉', '🔍', '📝',
        '📋', '📖', '🔧', '⚙️', '🚀', '💡', '⭐', '🎯', '🔥', '💻',
        '📱', '🌟', '🎨', '🔒', '🔓', '🛠️', '📈', '📉', '🔄', '⚡',
        '🎪', '🏗️', '🎭', '🎬', '🎪', '🎨', '🎯', '🎲', '🎰', '🎳',
        'ℹ️', '🌐', '📦', '🏠', '🔗', '📌', '🎵', '🎶', '🎤', '🎸'
    )
    
    $cleanedText = $Text
    
    # Remover iconos específicos
    foreach ($icon in $commonIcons) {
        $cleanedText = $cleanedText -replace [regex]::Escape($icon), ''
    }
    
    # Remover patrones de emojis Unicode (básico)
    $cleanedText = $cleanedText -replace '[\u{1F600}-\u{1F64F}]', ''  # emoticons
    $cleanedText = $cleanedText -replace '[\u{1F300}-\u{1F5FF}]', ''  # symbols & pictographs
    $cleanedText = $cleanedText -replace '[\u{1F680}-\u{1F6FF}]', ''  # transport & map symbols
    $cleanedText = $cleanedText -replace '[\u{2702}-\u{27B0}]', ''    # dingbats
    $cleanedText = $cleanedText -replace '[\u{1F900}-\u{1F9FF}]', ''  # supplemental symbols
    
    # Limpiar espacios extra
    $cleanedText = $cleanedText -replace '\s+', ' '
    
    # Limpiar líneas con solo espacios
    $lines = $cleanedText -split "`n"
    $cleanedLines = @()
    
    foreach ($line in $lines) {
        $trimmed = $line.TrimEnd()
        $cleanedLines += $trimmed
    }
    
    return ($cleanedLines -join "`n")
}

function Process-File {
    param(
        [string]$Path,
        [bool]$CreateBackup = $true,
        [bool]$ModifyInPlace = $false,
        [string]$Output = ""
    )
    
    if (-not (Test-Path $Path)) {
        Write-Host "❌ ERROR: Archivo no encontrado: $Path" -ForegroundColor Red
        return $false
    }
    
    try {
        # Leer archivo original
        $originalContent = Get-Content $Path -Raw -Encoding UTF8
        
        # Remover iconos
        $cleanedContent = Remove-EmojiIcons $originalContent
        
        # Verificar si hubo cambios
        if ($originalContent -eq $cleanedContent) {
            Write-Host "ℹ️  Sin cambios necesarios en: $(Split-Path $Path -Leaf)" -ForegroundColor Yellow
            return $true
        }
        
        # Crear backup si se solicita
        if ($CreateBackup -and $ModifyInPlace) {
            $timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
            $backupPath = $Path -replace '(\.[^.]+)$', "_backup_$timestamp`$1"
            Copy-Item $Path $backupPath
            Write-Host "📄 Backup creado: $(Split-Path $backupPath -Leaf)" -ForegroundColor Cyan
        }
        
        # Determinar archivo de salida
        if ($Output) {
            $outputPath = $Output
        } elseif ($ModifyInPlace) {
            $outputPath = $Path
        } else {
            $outputPath = $Path -replace '(\.[^.]+)$', '_clean$1'
        }
        
        # Guardar archivo limpio
        $cleanedContent | Out-File -FilePath $outputPath -Encoding UTF8 -NoNewline
        
        # Contar caracteres removidos
        $removedCount = $originalContent.Length - $cleanedContent.Length
        if ($removedCount -gt 0) {
            Write-Host "✅ Procesado: $(Split-Path $Path -Leaf)" -ForegroundColor Green
            Write-Host "   📊 Caracteres removidos: $removedCount" -ForegroundColor Gray
            Write-Host "   💾 Guardado en: $(Split-Path $outputPath -Leaf)" -ForegroundColor Gray
        }
        
        return $true
        
    } catch {
        Write-Host "❌ ERROR procesando $(Split-Path $Path -Leaf): $($_.Exception.Message)" -ForegroundColor Red
        return $false
    }
}

function Process-Directory {
    param(
        [string]$Path,
        [string[]]$Patterns = @("*.py", "*.js", "*.ts", "*.md", "*.txt"),
        [bool]$IsRecursive = $true,
        [bool]$CreateBackup = $true,
        [bool]$ModifyInPlace = $false
    )
    
    if (-not (Test-Path $Path)) {
        Write-Host "❌ ERROR: Directorio no encontrado: $Path" -ForegroundColor Red
        return $false
    }
    
    $processedCount = 0
    $errorCount = 0
    
    Write-Host "🔍 Procesando directorio: $Path" -ForegroundColor Cyan
    Write-Host "📁 Patrones de archivo: $($Patterns -join ', ')" -ForegroundColor Gray
    Write-Host "🔄 Recursivo: $(if ($IsRecursive) { 'Sí' } else { 'No' })" -ForegroundColor Gray
    Write-Host ("=" * 50) -ForegroundColor Gray
    
    # Encontrar archivos
    $filesToProcess = @()
    foreach ($pattern in $Patterns) {
        if ($IsRecursive) {
            $filesToProcess += Get-ChildItem -Path $Path -Filter $pattern -Recurse -File
        } else {
            $filesToProcess += Get-ChildItem -Path $Path -Filter $pattern -File
        }
    }
    
    # Remover duplicados
    $filesToProcess = $filesToProcess | Sort-Object FullName | Get-Unique -AsString
    
    if ($filesToProcess.Count -eq 0) {
        Write-Host "ℹ️  No se encontraron archivos que coincidan con los patrones especificados" -ForegroundColor Yellow
        return $true
    }
    
    Write-Host "📋 Archivos encontrados: $($filesToProcess.Count)" -ForegroundColor Cyan
    Write-Host ""
    
    # Procesar cada archivo
    foreach ($file in $filesToProcess) {
        if (Process-File -Path $file.FullName -CreateBackup $CreateBackup -ModifyInPlace $ModifyInPlace) {
            $processedCount++
        } else {
            $errorCount++
        }
    }
    
    Write-Host ""
    Write-Host ("=" * 50) -ForegroundColor Gray
    Write-Host "📊 RESUMEN DEL PROCESAMIENTO:" -ForegroundColor Cyan
    Write-Host "   ✅ Archivos procesados: $processedCount" -ForegroundColor Green
    Write-Host "   ❌ Errores: $errorCount" -ForegroundColor Red
    Write-Host "   📁 Total archivos: $($filesToProcess.Count)" -ForegroundColor Gray
    
    return ($errorCount -eq 0)
}

function Show-Preview {
    param([string]$Path)
    
    if (-not (Test-Path $Path)) {
        Write-Host "❌ ERROR: Archivo no encontrado: $Path" -ForegroundColor Red
        return $false
    }
    
    try {
        $originalContent = Get-Content $Path -Raw -Encoding UTF8
        $cleanedContent = Remove-EmojiIcons $originalContent
        
        if ($originalContent -eq $cleanedContent) {
            Write-Host "ℹ️  No se detectaron iconos en: $(Split-Path $Path -Leaf)" -ForegroundColor Yellow
            return $true
        }
        
        Write-Host "🔍 PREVIEW DE CAMBIOS PARA: $(Split-Path $Path -Leaf)" -ForegroundColor Cyan
        Write-Host ("=" * 60) -ForegroundColor Gray
        
        $originalLines = $originalContent -split "`n"
        $cleanedLines = $cleanedContent -split "`n"
        
        $changesCount = 0
        for ($i = 0; $i -lt [Math]::Min($originalLines.Length, $cleanedLines.Length); $i++) {
            if ($originalLines[$i] -ne $cleanedLines[$i]) {
                $changesCount++
                Write-Host "Línea $($i + 1):" -ForegroundColor Yellow
                Write-Host "  ANTES: $($originalLines[$i])" -ForegroundColor Red
                Write-Host "  DESPUÉS: $($cleanedLines[$i])" -ForegroundColor Green
                Write-Host ""
                
                if ($changesCount -ge 10) {
                    Write-Host "... y más cambios ..." -ForegroundColor Gray
                    break
                }
            }
        }
        
        $removedCount = $originalContent.Length - $cleanedContent.Length
        Write-Host "📊 Total caracteres a remover: $removedCount" -ForegroundColor Cyan
        
        return $true
        
    } catch {
        Write-Host "❌ ERROR en preview de $(Split-Path $Path -Leaf): $($_.Exception.Message)" -ForegroundColor Red
        return $false
    }
}

# Script principal
function Main {
    Write-Host "🧹 REMOVEDOR DE ICONOS EN CÓDIGO" -ForegroundColor Magenta
    Write-Host ("=" * 40) -ForegroundColor Gray
    
    # Validar parámetros
    if (-not $FilePath -and -not $DirectoryPath) {
        Write-Host "❌ ERROR: Debe especificar -FilePath o -DirectoryPath" -ForegroundColor Red
        Write-Host ""
        Write-Host "Ejemplos de uso:" -ForegroundColor Cyan
        Write-Host "  .\Remove-Icons.ps1 -FilePath 'archivo.py'" -ForegroundColor Gray
        Write-Host "  .\Remove-Icons.ps1 -FilePath 'archivo.py' -InPlace" -ForegroundColor Gray
        Write-Host "  .\Remove-Icons.ps1 -FilePath 'archivo.py' -OutputPath 'limpio.py'" -ForegroundColor Gray
        Write-Host "  .\Remove-Icons.ps1 -DirectoryPath '.' -Recursive" -ForegroundColor Gray
        Write-Host "  .\Remove-Icons.ps1 -DirectoryPath 'scripts' -FilePatterns '*.py','*.md'" -ForegroundColor Gray
        Write-Host "  .\Remove-Icons.ps1 -FilePath 'archivo.py' -Preview" -ForegroundColor Gray
        return
    }
    
    if ($FilePath -and $DirectoryPath) {
        Write-Host "❌ ERROR: No puede especificar ambos -FilePath y -DirectoryPath" -ForegroundColor Red
        return
    }
    
    $createBackup = -not $NoBackup
    
    if ($FilePath) {
        # Procesar archivo individual
        if ($Preview) {
            Show-Preview $FilePath
        } else {
            Process-File -Path $FilePath -CreateBackup $createBackup -ModifyInPlace $InPlace -Output $OutputPath
        }
    } elseif ($DirectoryPath) {
        # Procesar directorio
        if ($Preview) {
            Write-Host "🔍 MODO PREVIEW - Archivos que contienen iconos:" -ForegroundColor Cyan
            Write-Host ("=" * 50) -ForegroundColor Gray
            
            $filesWithIcons = 0
            foreach ($pattern in $FilePatterns) {
                $files = if ($Recursive) {
                    Get-ChildItem -Path $DirectoryPath -Filter $pattern -Recurse -File
                } else {
                    Get-ChildItem -Path $DirectoryPath -Filter $pattern -File
                }
                
                foreach ($file in $files) {
                    try {
                        $content = Get-Content $file.FullName -Raw -Encoding UTF8
                        $cleaned = Remove-EmojiIcons $content
                        if ($content -ne $cleaned) {
                            $filesWithIcons++
                            $removedCount = $content.Length - $cleaned.Length
                            Write-Host "📄 $($file.Name) - $removedCount caracteres a remover" -ForegroundColor Yellow
                        }
                    } catch {
                        # Ignorar errores en preview
                        continue
                    }
                }
            }
            
            if ($filesWithIcons -eq 0) {
                Write-Host "ℹ️  No se encontraron archivos con iconos" -ForegroundColor Yellow
            } else {
                Write-Host ""
                Write-Host "📊 Total archivos con iconos: $filesWithIcons" -ForegroundColor Cyan
            }
        } else {
            Process-Directory -Path $DirectoryPath -Patterns $FilePatterns -IsRecursive $Recursive -CreateBackup $createBackup -ModifyInPlace $InPlace
        }
    }
}

# Ejecutar script principal
Main

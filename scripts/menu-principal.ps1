# Menu Principal - Bootcamp AWS System
# Sistema interactivo de navegacion y gestion

param(
    [switch]$AutoReturn = $false
)

$rootPath = Split-Path -Parent $PSScriptRoot

function Show-MainMenu {
    Clear-Host
    Write-Host "===============================================" -ForegroundColor Cyan
    Write-Host "    BOOTCAMP AWS - SISTEMA DE GESTION" -ForegroundColor Cyan
    Write-Host "===============================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Selecciona una opcion:" -ForegroundColor Yellow
    Write-Host ""
    Write-Host " [1]  Ver estado actual del bootcamp" -ForegroundColor White
    Write-Host " [2]  Iniciar nueva sesion de clase" -ForegroundColor White
    Write-Host " [3]  Finalizar sesion actual" -ForegroundColor White
    Write-Host " [4]  Cargar documentacion de clase anterior" -ForegroundColor White
    Write-Host " [5]  Analizar contenido de archivo" -ForegroundColor White
    Write-Host " [6]  Generar documentacion automatica" -ForegroundColor White
    Write-Host " [7]  Ver dashboard de progreso" -ForegroundColor White
    Write-Host " [8]  Actualizar dashboard" -ForegroundColor White
    Write-Host ""
    Write-Host " [T]  Ejecutar pruebas del sistema" -ForegroundColor Green
    Write-Host " [V]  Validar configuracion del entorno" -ForegroundColor Green
    Write-Host " [D]  Ejecutar demostracion interactiva" -ForegroundColor Green
    Write-Host ""
    Write-Host " [H]  Ver ayuda y guias" -ForegroundColor Magenta
    Write-Host " [Q]  Salir" -ForegroundColor Red
    Write-Host ""
}

function Show-NextSteps {
    param([string]$Message, [string]$NextCommand = "", [bool]$ShowMenu = $true)
    
    Write-Host ""
    Write-Host "SIGUIENTE PASO:" -ForegroundColor Green
    Write-Host "===============" -ForegroundColor Green
    Write-Host $Message -ForegroundColor White
    
    if ($NextCommand) {
        Write-Host ""
        Write-Host "Comando a ejecutar:" -ForegroundColor Yellow
        Write-Host $NextCommand -ForegroundColor Cyan
    }
    
    if ($ShowMenu) {
        Write-Host ""
        Write-Host "Presiona [Enter] para volver al menu principal..." -ForegroundColor Gray
        if (-not $AutoReturn) {
            Read-Host
        }
    }
}

function Handle-StatusCheck {
    Write-Host "Verificando estado actual..." -ForegroundColor Yellow
    
    Push-Location $rootPath
    try {
        $output = & ".\scripts\content-analyzer.ps1" status 2>&1
        Write-Host $output
        
        Show-NextSteps "Estado verificado. Puedes iniciar una nueva sesion (opcion 2) o revisar el dashboard (opcion 7)."
    }
    catch {
        Write-Host "Error al verificar estado: $_" -ForegroundColor Red
        Show-NextSteps "Ejecuta la validacion del entorno (opcion V) para verificar la configuracion."
    }
    finally {
        Pop-Location
    }
}

function Handle-StartSession {
    Write-Host "Iniciando nueva sesion..." -ForegroundColor Yellow
    Write-Host ""
    
    # Mostrar clases disponibles
    Write-Host "Clases disponibles:" -ForegroundColor Cyan
    $classes = @(
        "clase-01: Introduccion a Cloud Computing y AWS",
        "clase-02: Consola de AWS y CLI", 
        "clase-03: Amazon EC2",
        "clase-04: Amazon ECS y EKS",
        "clase-05: Amazon S3",
        "clase-06: Amazon RDS y DynamoDB",
        "clase-07: Amazon VPC",
        "clase-08: IAM y Seguridad",
        "clase-09: CloudWatch y CloudTrail",
        "clase-10: Cost Management"
    )
    
    for ($i = 0; $i -lt $classes.Length; $i++) {
        Write-Host " [$($i+1)] $($classes[$i])" -ForegroundColor White
    }
    
    Write-Host ""
    Write-Host "Ingresa el numero de clase (1-10) o ID (ejemplo: clase-01):" -ForegroundColor Yellow
    $selection = Read-Host
    
    $claseId = ""
    if ($selection -match "^\d+$") {
        $num = [int]$selection
        if ($num -ge 1 -and $num -le 10) {
            $claseId = "clase-{0:D2}" -f $num
        }
    } elseif ($selection -match "^clase-\d+$") {
        $claseId = $selection
    }
    
    if ($claseId) {
        Push-Location $rootPath
        try {
            $output = & ".\scripts\content-analyzer.ps1" start $claseId 2>&1
            Write-Host $output
            
            Show-NextSteps "Sesion iniciada para $claseId. Ahora puedes cargar contenido anterior (opcion 4) o estudiar y luego finalizar la sesion (opcion 3)."
        }
        catch {
            Write-Host "Error al iniciar sesion: $_" -ForegroundColor Red
            Show-NextSteps "Verifica que el ID de clase sea correcto y el sistema este configurado."
        }
        finally {
            Pop-Location
        }
    } else {
        Write-Host "Seleccion invalida." -ForegroundColor Red
        Show-NextSteps "Intenta nuevamente con un numero del 1 al 10 o un ID como 'clase-01'."
    }
}

function Handle-EndSession {
    Write-Host "Finalizando sesion actual..." -ForegroundColor Yellow
    
    # Verificar sesiones activas
    Push-Location $rootPath
    try {
        $trackingData = Get-Content "data\tracking.json" | ConvertFrom-Json
        $activeSessions = @()
        
        $trackingData.sessions.PSObject.Properties | ForEach-Object {
            if ($_.Value.status -eq "active") {
                $activeSessions += $_.Name
            }
        }
        
        if ($activeSessions.Count -eq 0) {
            Write-Host "No hay sesiones activas." -ForegroundColor Yellow
            Show-NextSteps "Inicia una nueva sesion primero (opcion 2)."
            return
        }
        
        if ($activeSessions.Count -eq 1) {
            $claseId = $activeSessions[0]
        } else {
            Write-Host "Sesiones activas:" -ForegroundColor Cyan
            for ($i = 0; $i -lt $activeSessions.Count; $i++) {
                Write-Host " [$($i+1)] $($activeSessions[$i])" -ForegroundColor White
            }
            Write-Host ""
            Write-Host "Selecciona cual finalizar (1-$($activeSessions.Count)):" -ForegroundColor Yellow
            $selection = Read-Host
            
            if ($selection -match "^\d+$") {
                $num = [int]$selection
                if ($num -ge 1 -and $num -le $activeSessions.Count) {
                    $claseId = $activeSessions[$num - 1]
                }
            }
        }
        
        if ($claseId) {
            $output = & ".\scripts\content-analyzer.ps1" end $claseId 2>&1
            Write-Host $output
            
            Show-NextSteps "Sesion finalizada para $claseId. Puedes generar documentacion (opcion 6) o actualizar el dashboard (opcion 8)."
        } else {
            Write-Host "Seleccion invalida." -ForegroundColor Red
            Show-NextSteps "Intenta nuevamente seleccionando un numero valido."
        }
    }
    catch {
        Write-Host "Error al finalizar sesion: $_" -ForegroundColor Red
        Show-NextSteps "Verifica el estado del sistema con la opcion V."
    }
    finally {
        Pop-Location
    }
}

function Handle-LoadContent {
    Write-Host "CARGA INTELIGENTE DE DOCUMENTACION" -ForegroundColor Cyan
    Write-Host "==================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "El sistema analizara tu tema y sugerira la clase mas adecuada." -ForegroundColor Yellow
    Write-Host ""
    
    # Paso 1: Solicitar tema o contexto
    Write-Host "Ingresa el tema o contexto que quieres estudiar:" -ForegroundColor Yellow
    Write-Host "(Ejemplo: 'arquitecturas basicas orientadas a mensajes', 'seguridad en EC2', 'bases de datos NoSQL')" -ForegroundColor Gray
    $tema = Read-Host
    
    if (-not $tema) {
        Write-Host "Tema requerido para continuar." -ForegroundColor Red
        Show-NextSteps "Intenta nuevamente describiendo el tema que quieres estudiar."
        return
    }
    
    Write-Host ""
    Write-Host "Analizando tema: '$tema'..." -ForegroundColor Yellow
    
    Push-Location $rootPath
    try {
        # Paso 2: Llamar al analizador inteligente de temas
        $analysisResult = & ".\scripts\content-analyzer.ps1" analyze-topic $tema 2>&1
        
        if ($LASTEXITCODE -ne 0) {
            Write-Host "Error en analisis de tema. Usando modo manual..." -ForegroundColor Yellow
            Handle-LoadContent-Manual $tema
            return
        }
        
        # Mostrar resultado del analisis
        Write-Host $analysisResult
        Write-Host ""
        
        # Paso 3: Obtener sugerencia de clase con análisis completo
        Write-Host "Obteniendo sugerencia inteligente de clase..." -ForegroundColor Yellow
        $suggestionOutput = & ".\scripts\content-analyzer.ps1" suggest-class $tema 2>&1
        
        if ($LASTEXITCODE -eq 0 -and $suggestionOutput) {
            # Procesar la salida del análisis
            $lines = $suggestionOutput -split "`n"
            $claseId = ""
            $moduloSugerido = ""
            $nombreClase = ""
            $necesitaNuevoModulo = $false
            
            foreach ($line in $lines) {
                if ($line -match "Clase sugerida: (.+)") {
                    $claseId = $matches[1].Trim()
                }
                elseif ($line -match "Modulo: (.+)") {
                    $moduloSugerido = $matches[1].Trim()
                }
                elseif ($line -match "Nombre: (.+)") {
                    $nombreClase = $matches[1].Trim()
                }
                elseif ($line -match "nuevo modulo") {
                    $necesitaNuevoModulo = $true
                }
            }
            
            Write-Host ""
            Write-Host "=== RESULTADO DEL ANALISIS ===" -ForegroundColor Green
            Write-Host "Modulo sugerido: $moduloSugerido" -ForegroundColor Cyan
            Write-Host "Clase sugerida: $claseId" -ForegroundColor Cyan
            Write-Host "Nombre de clase: $nombreClase" -ForegroundColor Cyan
            
            if ($necesitaNuevoModulo) {
                Write-Host ""
                Write-Host "NOTA IMPORTANTE:" -ForegroundColor Yellow
                Write-Host "Se detecta que se necesita crear un nuevo modulo:" -ForegroundColor Yellow
                Write-Host "'Servicios de Aplicaciones' para temas de mensajeria y arquitecturas avanzadas" -ForegroundColor Yellow
                Write-Host ""
                Write-Host "Crear nuevo modulo automaticamente? [S/n]: " -NoNewline -ForegroundColor Yellow
                $createModule = Read-Host
                
                if ($createModule -eq "" -or $createModule.ToLower() -eq "s") {
                    Create-NewModule "Servicios de Aplicaciones"
                }
            }
            
            Write-Host ""
            Write-Host "Proceder con la clase sugerida? [S/n/m para manual]: " -NoNewline -ForegroundColor Yellow
            $confirmation = Read-Host
            
            if ($confirmation -eq "" -or $confirmation.ToLower() -eq "s") {
                Handle-LoadContent-WithClass $claseId $tema $nombreClase $moduloSugerido
            } elseif ($confirmation.ToLower() -eq "m") {
                Write-Host ""
                Handle-LoadContent-Manual $tema
            } else {
                Write-Host "Operacion cancelada." -ForegroundColor Yellow
                Show-NextSteps "Puedes reintentar con un tema diferente o usar la opcion manual."
            }
        } else {
            Write-Host "Error en analisis automatico. Procediendo con seleccion manual..." -ForegroundColor Yellow
            Handle-LoadContent-Manual $tema
        }
    }
    catch {
        Write-Host "Error en analisis inteligente: $_" -ForegroundColor Red
        Write-Host "Cambiando a modo manual..." -ForegroundColor Yellow
        Handle-LoadContent-Manual $tema
    }
    finally {
        Pop-Location
    }
}

function Handle-LoadContent-Manual {
    param([string]$tema)
    
    Write-Host ""
    Write-Host "SELECCION MANUAL DE CLASE" -ForegroundColor Cyan
    Write-Host "=========================" -ForegroundColor Cyan
    Write-Host "Tema: $tema" -ForegroundColor Gray
    Write-Host ""
    
    # Mostrar clases disponibles con sus temas
    $classes = @{
        "clase-01" = "Introduccion a Cloud Computing y AWS"
        "clase-02" = "Consola de AWS y CLI"
        "clase-03" = "Amazon EC2 - Computacion"
        "clase-04" = "Amazon ECS y EKS - Contenedores"
        "clase-05" = "Amazon S3 - Almacenamiento"
        "clase-06" = "Amazon RDS y DynamoDB - Bases de Datos"
        "clase-07" = "Amazon VPC - Redes"
        "clase-08" = "IAM y Seguridad"
        "clase-09" = "CloudWatch y CloudTrail - Monitoreo"
        "clase-10" = "Cost Management - Costos"
    }
    
    Write-Host "Clases disponibles:" -ForegroundColor Yellow
    $i = 1
    foreach ($class in $classes.Keys | Sort-Object) {
        Write-Host " [$i] $class : $($classes[$class])" -ForegroundColor White
        $i++
    }
    Write-Host " [N] Crear nueva clase para este tema" -ForegroundColor Green
    Write-Host ""
    
    Write-Host "Selecciona una opcion (1-$($classes.Count) o N): " -NoNewline -ForegroundColor Yellow
    $selection = Read-Host
    
    $claseId = ""
    if ($selection.ToLower() -eq "n") {
        $claseId = Create-NewClass $tema
    } elseif ($selection -match "^\d+$") {
        $num = [int]$selection
        if ($num -ge 1 -and $num -le $classes.Count) {
            $sortedKeys = $classes.Keys | Sort-Object
            $claseId = $sortedKeys[$num - 1]
        }
    }
    
    if ($claseId) {
        Handle-LoadContent-WithClass $claseId $tema
    } else {
        Write-Host "Seleccion invalida." -ForegroundColor Red
        Show-NextSteps "Intenta nuevamente con una opcion valida."
    }
}

function Handle-LoadContent-WithClass {
    param([string]$claseId, [string]$tema, [string]$nombreClase = "", [string]$modulo = "")
    
    Write-Host ""
    Write-Host "CARGA DE DOCUMENTOS" -ForegroundColor Cyan
    Write-Host "===================" -ForegroundColor Cyan
    Write-Host "Clase seleccionada: $claseId" -ForegroundColor Green
    Write-Host "Tema: $tema" -ForegroundColor Gray
    if ($nombreClase) {
        Write-Host "Nombre completo: $nombreClase" -ForegroundColor Gray
    }
    if ($modulo) {
        Write-Host "Modulo: $modulo" -ForegroundColor Gray
    }
    Write-Host ""
    
    # Determinar directorio de destino
    $targetDir = "clases\$claseId\material-carga"
    $fullTargetPath = Join-Path $rootPath $targetDir
    
    # Crear directorio si no existe
    if (-not (Test-Path $fullTargetPath)) {
        New-Item -ItemType Directory -Path $fullTargetPath -Force | Out-Null
        Write-Host "Directorio creado: $targetDir" -ForegroundColor Green
    }
    
    # NUEVA FUNCIONALIDAD: Verificar archivos ya procesados
    Write-Host "🔍 VERIFICANDO ARCHIVOS EXISTENTES..." -ForegroundColor Yellow
    $existingFiles = Get-ExistingProcessedFiles $claseId $fullTargetPath
    
    if ($existingFiles.Count -gt 0) {
        Write-Host ""
        Write-Host "📋 ARCHIVOS YA PROCESADOS ENCONTRADOS:" -ForegroundColor Green
        
        $processedCount = 0
        $unprocessedCount = 0
        
        foreach ($file in $existingFiles) {
            $status = if ($file.IsProcessed) { "✅ PROCESADO" } else { "⏳ PENDIENTE" }
            $statusColor = if ($file.IsProcessed) { "Green" } else { "Yellow" }
            
            Write-Host " - $($file.Name) ($status)" -ForegroundColor $statusColor
            if ($file.IsProcessed) {
                Write-Host "   Procesado: $($file.ProcessedDate)" -ForegroundColor Gray
                Write-Host "   Conceptos: $($file.ConceptCount)" -ForegroundColor Gray
                $processedCount++
            } else {
                $unprocessedCount++
            }
        }
        
        Write-Host ""
        Write-Host "📊 RESUMEN:" -ForegroundColor Cyan
        Write-Host "   Archivos procesados: $processedCount" -ForegroundColor Green
        Write-Host "   Archivos pendientes: $unprocessedCount" -ForegroundColor Yellow
        Write-Host "   Total archivos: $($existingFiles.Count)" -ForegroundColor White
        Write-Host ""
        
        # Menú de opciones para archivos existentes
        Write-Host "OPCIONES DISPONIBLES:" -ForegroundColor Yellow
        Write-Host "1. Reprocesar todos los archivos existentes" -ForegroundColor White
        Write-Host "2. Solo procesar archivos pendientes" -ForegroundColor White
        Write-Host "3. Agregar nuevos archivos" -ForegroundColor White
        Write-Host "4. Ver historial detallado de procesamientos" -ForegroundColor White
        Write-Host "5. Limpiar y empezar de nuevo" -ForegroundColor White
        Write-Host ""
        Write-Host "Selecciona una opcion [1-5]: " -NoNewline -ForegroundColor Yellow
        $choice = Read-Host
        
        switch ($choice) {
            "1" { 
                return Handle-ReprocessAllFiles $claseId $tema $existingFiles 
            }
            "2" { 
                return Handle-ProcessPendingFiles $claseId $tema $existingFiles 
            }
            "3" { 
                # Continúa con el flujo normal para agregar archivos
                Write-Host ""
                Write-Host "Modo: AGREGAR NUEVOS ARCHIVOS" -ForegroundColor Green
            }
            "4" { 
                return Show-ProcessingHistory $claseId $existingFiles
            }
            "5" { 
                return Handle-CleanAndRestart $claseId $tema $fullTargetPath
            }
            default { 
                Write-Host "Opcion invalida. Continuando con agregar nuevos archivos..." -ForegroundColor Yellow
            }
        }
    } else {
        Write-Host "No se encontraron archivos previamente procesados." -ForegroundColor Gray
        Write-Host "Modo: PRIMERA CARGA DE ARCHIVOS" -ForegroundColor Green
    }
    
    Write-Host ""
    Write-Host "DIRECTORIO DE CARGA:" -ForegroundColor Yellow
    Write-Host "$fullTargetPath" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "INSTRUCCIONES:" -ForegroundColor Yellow
    Write-Host "1. Abre el Explorador de Windows en la ruta de arriba" -ForegroundColor White
    Write-Host "2. Copia tus archivos de documentacion (.txt, .md, .pdf, .docx)" -ForegroundColor White
    Write-Host "3. Puedes copiar multiples archivos relacionados al tema" -ForegroundColor White
    Write-Host "4. Los archivos seran analizados para extraer conceptos AWS" -ForegroundColor White
    Write-Host ""
    
    # Opción para abrir el directorio automáticamente
    Write-Host "Abrir directorio en Explorador de Windows? [S/n]: " -NoNewline -ForegroundColor Yellow
    $openDir = Read-Host
    
    if ($openDir -eq "" -or $openDir.ToLower() -eq "s") {
        try {
            Start-Process "explorer.exe" -ArgumentList $fullTargetPath
            Write-Host "Directorio abierto en Explorador de Windows" -ForegroundColor Green
        }
        catch {
            Write-Host "No se pudo abrir el explorador automaticamente" -ForegroundColor Yellow
        }
    }
    
    Write-Host ""
    Write-Host "Presiona [Enter] cuando hayas copiado los archivos..." -ForegroundColor Green
    Read-Host
    
    # Verificar archivos en el directorio con mejor detección
    Write-Host "Verificando archivos en el directorio..." -ForegroundColor Yellow
    Write-Host "Ruta: $fullTargetPath" -ForegroundColor Gray
    
    # Primera verificación: todos los archivos
    $allFiles = Get-ChildItem $fullTargetPath -File -ErrorAction SilentlyContinue
    Write-Host "Archivos encontrados (todos): $($allFiles.Count)" -ForegroundColor Gray
    
    if ($allFiles.Count -gt 0) {
        Write-Host "Lista de todos los archivos:" -ForegroundColor Gray
        foreach ($f in $allFiles) {
            Write-Host " - $($f.Name) (Extension: $($f.Extension), Tamaño: $([math]::Round($f.Length / 1KB, 1)) KB)" -ForegroundColor Gray
        }
    }
    
    # Segunda verificación: archivos soportados con múltiples patrones
    $supportedExtensions = @("*.txt", "*.md", "*.pdf", "*.docx", "*.TXT", "*.MD", "*.PDF", "*.DOCX")
    $files = @()
    
    foreach ($ext in $supportedExtensions) {
        $matchingFiles = Get-ChildItem $fullTargetPath -File -Filter $ext -ErrorAction SilentlyContinue
        $files += $matchingFiles
    }
    
    # Eliminar duplicados si los hay
    $files = $files | Sort-Object FullName | Get-Unique -AsString
    
    Write-Host "Archivos soportados encontrados: $($files.Count)" -ForegroundColor Yellow
    
    if ($files.Count -eq 0) {
        Write-Host ""
        Write-Host "DIAGNOSTICO:" -ForegroundColor Red
        Write-Host "No se encontraron archivos soportados en el directorio." -ForegroundColor Red
        Write-Host "Directorio verificado: $fullTargetPath" -ForegroundColor Yellow
        Write-Host ""
        Write-Host "Extensiones soportadas:" -ForegroundColor Gray
        Write-Host " - .txt (archivos de texto)" -ForegroundColor Gray
        Write-Host " - .md (archivos Markdown)" -ForegroundColor Gray
        Write-Host " - .pdf (archivos PDF)" -ForegroundColor Gray
        Write-Host " - .docx (documentos de Word)" -ForegroundColor Gray
        Write-Host ""
        
        if ($allFiles.Count -gt 0) {
            Write-Host "ARCHIVOS PRESENTES PERO NO SOPORTADOS:" -ForegroundColor Yellow
            foreach ($f in $allFiles) {
                Write-Host " - $($f.Name) (Extension: $($f.Extension))" -ForegroundColor Yellow
            }
            Write-Host ""
            Write-Host "Considera renombrar los archivos con extensiones correctas." -ForegroundColor Yellow
        }
        
        Write-Host "ACCIONES SUGERIDAS:" -ForegroundColor Cyan
        Write-Host "1. Verifica que los archivos esten en: $fullTargetPath" -ForegroundColor White
        Write-Host "2. Asegurate de que tengan extensiones validas (.txt, .md, .pdf, .docx)" -ForegroundColor White
        Write-Host "3. Verifica permisos de lectura en el directorio" -ForegroundColor White
        Write-Host ""
        
        Write-Host "Reintentar verificacion? [S/n]: " -NoNewline -ForegroundColor Yellow
        $retry = Read-Host
        
        if ($retry -eq "" -or $retry.ToLower() -eq "s") {
            # Reintentar la verificación
            return Handle-LoadContent-WithClass $claseId $tema $nombreClase $modulo
        } else {
            Show-NextSteps "Copia los archivos al directorio indicado y ejecuta nuevamente la opcion 4."
            return
        }
    }
    
    Write-Host "ARCHIVOS ENCONTRADOS:" -ForegroundColor Green
    foreach ($file in $files) {
        $size = [math]::Round($file.Length / 1KB, 1)
        Write-Host " - $($file.Name) ($($size) KB)" -ForegroundColor White
    }
    Write-Host ""
    
    Write-Host "CONFIRMACION DE ANALISIS:" -ForegroundColor Yellow
    Write-Host "Los archivos seran analizados para:" -ForegroundColor Gray
    Write-Host "- Extraer conceptos y servicios AWS" -ForegroundColor Gray
    Write-Host "- Identificar patrones arquitectonicos" -ForegroundColor Gray
    Write-Host "- Generar documentacion estructurada" -ForegroundColor Gray
    Write-Host "- Crear ejercicios practicos sugeridos" -ForegroundColor Gray
    Write-Host ""
    Write-Host "Proceder con el analisis? [S/n]: " -NoNewline -ForegroundColor Yellow
    $confirm = Read-Host
    
    if ($confirm -eq "" -or $confirm.ToLower() -eq "s") {
        # Procesar cada archivo
        $processedFiles = 0
        $totalConcepts = 0
        
        foreach ($file in $files) {
            Write-Host ""
            Write-Host "Procesando: $($file.Name)..." -ForegroundColor Yellow
            
            try {
                # Pasar tema como parámetro adicional para mejor contexto
                $output = & ".\scripts\content-analyzer.ps1" load $claseId $file.FullName $tema 2>&1
                
                if ($LASTEXITCODE -eq 0) {
                    Write-Host $output
                    $processedFiles++
                    
                    # Contar conceptos extraidos (aproximado)
                    if ($output -match "(\d+) conceptos") {
                        $totalConcepts += [int]$matches[1]
                    }
                } else {
                    Write-Host "Error procesando archivo:" -ForegroundColor Red
                    Write-Host $output -ForegroundColor Red
                }
            }
            catch {
                Write-Host "Error procesando $($file.Name): $_" -ForegroundColor Red
            }
        }
        
        Write-Host ""
        Write-Host "=== PROCESAMIENTO COMPLETADO ===" -ForegroundColor Green
        Write-Host "Archivos procesados: $processedFiles/$($files.Count)" -ForegroundColor Cyan
        Write-Host "Conceptos extraidos: ~$totalConcepts" -ForegroundColor Cyan
        Write-Host "Clase: $claseId - $nombreClase" -ForegroundColor Cyan
        Write-Host "=================================" -ForegroundColor Green
        
        # Crear archivo de información de la clase si no existe
        $classInfoPath = Join-Path $rootPath "clases\$claseId\info-clase.md"
        if (-not (Test-Path $classInfoPath)) {
            $classInfo = @"
# $nombreClase

**ID de Clase:** $claseId
**Modulo:** $modulo
**Tema Principal:** $tema
**Fecha de Creacion:** $(Get-Date -Format "dd/MM/yyyy HH:mm")

## Descripcion

Esta clase fue generada automaticamente basada en el analisis inteligente del tema: **$tema**

Los servicios AWS identificados y la arquitectura sugerida se han utilizado para estructurar el contenido educativo.

## Archivos Procesados

$($files | ForEach-Object { "- " + $_.Name + " (" + [math]::Round($_.Length / 1KB, 1) + " KB)" } | Out-String)

## Generacion Automatica

- Analisis de contenido: Completado
- Documentacion: Generada automaticamente  
- Ejercicios practicos: Incluidos
- Conceptos AWS: Extraidos y organizados

---
*Generado por el Sistema de Gestion Bootcamp AWS*
"@
            $classInfo | Out-File -FilePath $classInfoPath -Encoding UTF8
            Write-Host "Archivo de informacion creado: info-clase.md" -ForegroundColor Green
        }
        
        Show-NextSteps "Documentacion cargada y procesada para $claseId. Revisa la documentacion generada en clases\$claseId\ o actualiza el dashboard (opcion 8) para ver el progreso actualizado."
    } else {
        Show-NextSteps "Operacion cancelada. Los archivos permanecen en el directorio para procesamiento posterior."
    }
}

function Get-ClassInfo {
    param([string]$claseId)
    
    $classMap = @{
        "clase-01" = @{ Title = "Introduccion a Cloud Computing y AWS"; Module = "Fundamentos" }
        "clase-02" = @{ Title = "Consola de AWS y CLI"; Module = "Fundamentos" }
        "clase-03" = @{ Title = "Amazon EC2"; Module = "Computacion" }
        "clase-04" = @{ Title = "Amazon ECS y EKS"; Module = "Computacion" }
        "clase-05" = @{ Title = "Amazon S3"; Module = "Almacenamiento" }
        "clase-06" = @{ Title = "Amazon RDS y DynamoDB"; Module = "Almacenamiento" }
        "clase-07" = @{ Title = "Amazon VPC"; Module = "Redes" }
        "clase-08" = @{ Title = "IAM y Seguridad"; Module = "Redes" }
        "clase-09" = @{ Title = "CloudWatch y CloudTrail"; Module = "Monitoreo" }
        "clase-10" = @{ Title = "Cost Management"; Module = "Monitoreo" }
    }
    
    if ($classMap.ContainsKey($claseId)) {
        return $classMap[$claseId]
    } else {
        return @{ Title = "Clase personalizada"; Module = "Personalizado" }
    }
}

function Create-NewClass {
    param([string]$tema)
    
    Write-Host ""
    Write-Host "CREAR NUEVA CLASE" -ForegroundColor Green
    Write-Host "=================" -ForegroundColor Green
    Write-Host "Tema: $tema" -ForegroundColor Gray
    Write-Host ""
    
    # Sugerir ID basado en el numero siguiente
    $existingClasses = Get-ChildItem "clases" -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -match "^clase-\d+$" }
    $maxNumber = 10
    if ($existingClasses) {
        $numbers = $existingClasses | ForEach-Object { [int]($_.Name -replace "clase-", "") }
        $maxNumber = ($numbers | Measure-Object -Maximum).Maximum
    }
    $suggestedId = "clase-{0:D2}" -f ($maxNumber + 1)
    
    Write-Host "ID sugerido: $suggestedId" -ForegroundColor Cyan
    Write-Host "Ingresa un ID personalizado o presiona [Enter] para usar el sugerido:" -ForegroundColor Yellow
    $customId = Read-Host
    
    $newClaseId = if ($customId) { $customId } else { $suggestedId }
    
    Write-Host "Ingresa el titulo completo de la clase:" -ForegroundColor Yellow
    $title = Read-Host
    
    if (-not $title) {
        $title = $tema
    }
    
    # Crear estructura de la nueva clase
    $classDir = Join-Path $rootPath "clases\$newClaseId"
    if (-not (Test-Path $classDir)) {
        New-Item -ItemType Directory -Path $classDir -Force | Out-Null
        Write-Host "Clase creada: $newClaseId - $title" -ForegroundColor Green
        
        # Crear archivo de informacion de la clase
        $classInfo = @"
# $title

**ID:** $newClaseId
**Tema principal:** $tema
**Fecha de creacion:** $(Get-Date -Format "dd/MM/yyyy")

## Descripcion

Esta clase fue creada automaticamente para cubrir el tema: **$tema**

## Contenido

(Se generara automaticamente al cargar la documentacion)
"@
        $classInfo | Out-File -FilePath (Join-Path $classDir "info.md") -Encoding UTF8
    }
    
    return $newClaseId
}

function Create-NewModule {
    param([string]$moduleName)
    
    Write-Host ""
    Write-Host "CREANDO NUEVO MODULO" -ForegroundColor Green
    Write-Host "====================" -ForegroundColor Green
    Write-Host "Modulo: $moduleName" -ForegroundColor Cyan
    Write-Host ""
    
    # Actualizar README.MD para incluir el nuevo módulo
    $readmePath = Join-Path $rootPath "README.MD"
    if (Test-Path $readmePath) {
        try {
            $readmeContent = Get-Content $readmePath -Raw
            
            # Buscar la sección de módulos y agregar el nuevo
            if ($readmeContent -match "### Modulos del Bootcamp") {
                $newModuleEntry = "6. [Módulo 6: $moduleName](#modulo-6-aplicaciones)"
                
                if ($readmeContent -notmatch [regex]::Escape($moduleName)) {
                    $updatedContent = $readmeContent -replace "(5\. \[Módulo 5: Monitoreo y Optimización\]\(#modulo-5-monitoreo\))", "`$1`n$newModuleEntry"
                    $updatedContent | Out-File -FilePath $readmePath -Encoding UTF8
                    Write-Host "README.MD actualizado con nuevo modulo" -ForegroundColor Green
                }
            }
        }
        catch {
            Write-Host "No se pudo actualizar README.MD automaticamente" -ForegroundColor Yellow
        }
    }
    
    Write-Host "Modulo '$moduleName' configurado" -ForegroundColor Green
    Write-Host "Las clases 11-15 estaran disponibles para este modulo" -ForegroundColor Cyan
}

function Handle-AnalyzeContent {
    Write-Host "Analizando contenido de archivo..." -ForegroundColor Yellow
    Write-Host ""
    
    Write-Host "Ingresa el ID de la clase (ejemplo: clase-01):" -ForegroundColor Yellow
    $claseId = Read-Host
    
    Write-Host "Ingresa la ruta del archivo a analizar:" -ForegroundColor Yellow
    $filePath = Read-Host
    
    if (-not $claseId -or -not $filePath) {
        Write-Host "ID de clase y ruta de archivo son requeridos." -ForegroundColor Red
        Show-NextSteps "Intenta nuevamente proporcionando ambos valores."
        return
    }
    
    Push-Location $rootPath
    try {
        if (-not (Test-Path $filePath)) {
            Write-Host "Archivo no encontrado: $filePath" -ForegroundColor Red
            Show-NextSteps "Verifica que la ruta del archivo sea correcta."
            return
        }
        
        $output = & ".\scripts\content-analyzer.ps1" analyze $claseId $filePath 2>&1
        Write-Host $output
        
        Show-NextSteps "Analisis completado para $claseId. Puedes generar documentacion completa (opcion 6) o cargar el contenido (opcion 4)."
    }
    catch {
        Write-Host "Error al analizar contenido: $_" -ForegroundColor Red
        Show-NextSteps "Verifica el archivo y la configuracion del sistema."
    }
    finally {
        Pop-Location
    }
}

function Handle-GenerateDocumentation {
    Write-Host "Generando documentacion automatica..." -ForegroundColor Yellow
    Write-Host ""
    
    Write-Host "Ingresa el ID de la clase (ejemplo: clase-01):" -ForegroundColor Yellow
    $claseId = Read-Host
    
    if (-not $claseId) {
        Write-Host "ID de clase requerido." -ForegroundColor Red
        Show-NextSteps "Intenta nuevamente proporcionando un ID valido."
        return
    }
    
    Push-Location $rootPath
    try {
        $output = & ".\scripts\content-analyzer.ps1" generate $claseId 2>&1
        Write-Host $output
        
        Show-NextSteps "Documentacion generada para $claseId. Revisa los archivos en clases\$claseId\ o actualiza el dashboard (opcion 8)."
    }
    catch {
        Write-Host "Error al generar documentacion: $_" -ForegroundColor Red
        Show-NextSteps "Verifica que la clase tenga contenido analizado previamente."
    }
    finally {
        Pop-Location
    }
}

function Handle-ViewDashboard {
    Write-Host "Mostrando dashboard de progreso..." -ForegroundColor Yellow
    
    Push-Location $rootPath
    try {
        if (Test-Path "dashboard.md") {
            $content = Get-Content "dashboard.md" | Select-Object -First 50
            $content | ForEach-Object { Write-Host $_ }
            
            if ((Get-Content "dashboard.md").Count -gt 50) {
                Write-Host "... (contenido truncado, ver archivo completo: dashboard.md)" -ForegroundColor Gray
            }
            
            Show-NextSteps "Dashboard mostrado. Para ver el archivo completo abre dashboard.md o actualiza con la opcion 8."
        } else {
            Write-Host "Dashboard no encontrado." -ForegroundColor Yellow
            Show-NextSteps "Genera el dashboard primero con la opcion 8."
        }
    }
    catch {
        Write-Host "Error al mostrar dashboard: $_" -ForegroundColor Red
        Show-NextSteps "Verifica que el archivo dashboard.md exista o genera uno nuevo (opcion 8)."
    }
    finally {
        Pop-Location
    }
}

function Handle-UpdateDashboard {
    Write-Host "Actualizando dashboard..." -ForegroundColor Yellow
    
    Push-Location $rootPath
    try {
        $output = & ".\scripts\generate-dashboard.ps1" 2>&1
        Write-Host $output
        
        Show-NextSteps "Dashboard actualizado. Puedes verlo con la opcion 7 o abrir el archivo dashboard.md."
    }
    catch {
        Write-Host "Error al actualizar dashboard: $_" -ForegroundColor Red
        Show-NextSteps "Verifica la configuracion del sistema con la opcion V."
    }
    finally {
        Pop-Location
    }
}

function Handle-RunTests {
    Write-Host "Ejecutando pruebas del sistema..." -ForegroundColor Yellow
    Write-Host ""
    
    Write-Host "Opciones de prueba:" -ForegroundColor Cyan
    Write-Host " [1] Pruebas basicas" -ForegroundColor White
    Write-Host " [2] Pruebas de analisis" -ForegroundColor White
    Write-Host " [3] Pruebas de integracion" -ForegroundColor White
    Write-Host " [4] Suite completa de pruebas" -ForegroundColor White
    Write-Host ""
    Write-Host "Selecciona una opcion (1-4):" -ForegroundColor Yellow
    $option = Read-Host
    
    $testParam = ""
    switch ($option) {
        "1" { $testParam = "-TestBasic" }
        "2" { $testParam = "-TestAnalysis" }
        "3" { $testParam = "-TestIntegration" }
        "4" { $testParam = "-RunAll" }
        default {
            Write-Host "Opcion invalida." -ForegroundColor Red
            Show-NextSteps "Selecciona un numero del 1 al 4."
            return
        }
    }
    
    Push-Location $rootPath
    try {
        $output = & ".\scripts\run-tests.ps1" $testParam 2>&1
        Write-Host $output
        
        Show-NextSteps "Pruebas completadas. Si hay errores, ejecuta la validacion del entorno (opcion V) para diagnosticar."
    }
    catch {
        Write-Host "Error al ejecutar pruebas: $_" -ForegroundColor Red
        Show-NextSteps "Verifica la instalacion y configuracion del sistema."
    }
    finally {
        Pop-Location
    }
}

function Handle-ValidateEnvironment {
    Write-Host "Validando configuracion del entorno..." -ForegroundColor Yellow
    
    Push-Location $rootPath
    try {
        $output = & ".\scripts\validate-environment.ps1" 2>&1
        Write-Host $output
        
        Show-NextSteps "Validacion completada. Si hay errores, corrigelos antes de usar el sistema."
    }
    catch {
        Write-Host "Error en validacion: $_" -ForegroundColor Red
        Show-NextSteps "El sistema puede tener problemas de configuracion. Revisa los archivos de scripts."
    }
    finally {
        Pop-Location
    }
}

function Handle-RunDemo {
    Write-Host "Ejecutando demostracion interactiva..." -ForegroundColor Yellow
    Write-Host ""
    
    Write-Host "Opciones de demostracion:" -ForegroundColor Cyan
    Write-Host " [1] Demostracion automatica (5-10 minutos)" -ForegroundColor White
    Write-Host " [2] Demostracion interactiva paso a paso" -ForegroundColor White
    Write-Host ""
    Write-Host "Selecciona una opcion (1-2):" -ForegroundColor Yellow
    $option = Read-Host
    
    $demoParam = ""
    switch ($option) {
        "1" { $demoParam = "-AutoRun" }
        "2" { $demoParam = "-Interactive" }
        default {
            Write-Host "Opcion invalida." -ForegroundColor Red
            Show-NextSteps "Selecciona 1 para demo automatica o 2 para interactiva."
            return
        }
    }
    
    Push-Location $rootPath
    try {
        $output = & ".\scripts\demo-system.ps1" $demoParam 2>&1
        Write-Host $output
        
        Show-NextSteps "Demostracion completada. Puedes revisar los archivos generados o usar el sistema normalmente."
    }
    catch {
        Write-Host "Error en demostracion: $_" -ForegroundColor Red
        Show-NextSteps "Verifica que el sistema este configurado correctamente (opcion V)."
    }
    finally {
        Pop-Location
    }
}

function Handle-ShowHelp {
    Clear-Host
    Write-Host "AYUDA Y GUIAS DEL SISTEMA" -ForegroundColor Cyan
    Write-Host "==========================" -ForegroundColor Cyan
    Write-Host ""
    
    Write-Host "ARCHIVOS DE DOCUMENTACION:" -ForegroundColor Yellow
    Write-Host "- README.MD: Documentacion principal del repositorio"
    Write-Host "- TESTING.md: Instrucciones detalladas de prueba"
    Write-Host "- recursos/guia-seguimiento.md: Como usar el sistema de tracking"
    Write-Host "- recursos/guia-analisis-contenido.md: Como cargar clases anteriores"
    Write-Host ""
    
    Write-Host "FLUJO BASICO DE USO:" -ForegroundColor Yellow
    Write-Host "1. Validar entorno (opcion V)"
    Write-Host "2. Ver estado actual (opcion 1)"
    Write-Host "3. Iniciar sesion de clase (opcion 2)" 
    Write-Host "4. Cargar contenido anterior si es necesario (opcion 4)"
    Write-Host "5. Estudiar y luego finalizar sesion (opcion 3)"
    Write-Host "6. Generar documentacion (opcion 6)"
    Write-Host "7. Actualizar dashboard (opcion 8)"
    Write-Host ""
    
    Write-Host "COMANDOS DIRECTOS (sin menu):" -ForegroundColor Yellow
    Write-Host ".\scripts\content-analyzer.ps1 status"
    Write-Host ".\scripts\content-analyzer.ps1 start clase-01"
    Write-Host ".\scripts\content-analyzer.ps1 end clase-01"
    Write-Host ".\scripts\content-analyzer.ps1 load clase-01 archivo.txt"
    Write-Host ".\scripts\generate-dashboard.ps1"
    Write-Host ".\scripts\validate-environment.ps1"
    Write-Host ""
    
    Write-Host "SOLUCION DE PROBLEMAS:" -ForegroundColor Yellow
    Write-Host "- Si hay errores: Ejecutar validacion de entorno (opcion V)"
    Write-Host "- Si falta Python: Instalar Python 3.7+ desde python.org"
    Write-Host "- Si hay problemas de permisos: Set-ExecutionPolicy RemoteSigned -Scope CurrentUser"
    Write-Host "- Para pruebas completas: Ejecutar suite de pruebas (opcion T)"
    Write-Host ""
    
    Show-NextSteps "Documentacion mostrada. Consulta los archivos .md para mas detalles."
}

# Bucle principal del menu
do {
    Show-MainMenu
    Write-Host "Ingresa tu seleccion: " -NoNewline -ForegroundColor Yellow
    $choice = Read-Host
    
    switch ($choice.ToUpper()) {
        "1" { Handle-StatusCheck }
        "2" { Handle-StartSession }
        "3" { Handle-EndSession }
        "4" { Handle-LoadContent }
        "5" { Handle-AnalyzeContent }
        "6" { Handle-GenerateDocumentation }
        "7" { Handle-ViewDashboard }
        "8" { Handle-UpdateDashboard }
        "T" { Handle-RunTests }
        "V" { Handle-ValidateEnvironment }
        "D" { Handle-RunDemo }
        "H" { Handle-ShowHelp }
        "Q" { 
            Write-Host ""
            Write-Host "Saliendo del sistema..." -ForegroundColor Green
            Write-Host "Gracias por usar el Bootcamp AWS System!" -ForegroundColor Cyan
            break 
        }
        default {
            Write-Host ""
            Write-Host "Opcion invalida. Presiona [Enter] para continuar..." -ForegroundColor Red
            if (-not $AutoReturn) {
                Read-Host
            }
        }
    }
} while ($true)

# =====================================
# NUEVAS FUNCIONES PARA GESTIÓN DE ARCHIVOS PROCESADOS
# =====================================

function Get-ExistingProcessedFiles {
    param([string]$claseId, [string]$targetPath)
    
    $results = @()
    
    # Leer datos del tracker para obtener historial de procesamientos
    $trackingFile = Join-Path $rootPath "data\tracking.json"
    $trackingData = $null
    
    if (Test-Path $trackingFile) {
        try {
            $trackingData = Get-Content $trackingFile -Raw | ConvertFrom-Json
        }
        catch {
            Write-Host "Advertencia: No se pudo leer data\tracking.json" -ForegroundColor Yellow
        }
    }
    
    # Obtener archivos físicos en el directorio
    $supportedExtensions = @("*.txt", "*.md", "*.pdf", "*.docx", "*.TXT", "*.MD", "*.PDF", "*.DOCX")
    $physicalFiles = @()
    
    foreach ($ext in $supportedExtensions) {
        $matchingFiles = Get-ChildItem $targetPath -File -Filter $ext -ErrorAction SilentlyContinue
        $physicalFiles += $matchingFiles
    }
    
    # Eliminar duplicados
    $physicalFiles = $physicalFiles | Sort-Object FullName | Get-Unique -AsString
    
    # Verificar estado de cada archivo
    foreach ($file in $physicalFiles) {
        $fileInfo = @{
            Name = $file.Name
            FullPath = $file.FullName
            Size = [math]::Round($file.Length / 1KB, 1)
            LastModified = $file.LastWriteTime
            IsProcessed = $false
            ProcessedDate = $null
            ConceptCount = 0
            AnalysisId = $null
        }
        
        # Buscar en el historial de tracking si existe
        if ($trackingData -and $trackingData.sessions -and $trackingData.sessions.$claseId) {
            $session = $trackingData.sessions.$claseId
            
            if ($session.content_analysis) {
                foreach ($analysis in $session.content_analysis) {
                    # Verificar si este archivo fue procesado
                    $analysisSource = Split-Path $analysis.content_source -Leaf
                    if ($analysisSource -eq $file.Name) {
                        $fileInfo.IsProcessed = $true
                        $fileInfo.ProcessedDate = $analysis.analysis_date
                        $fileInfo.ConceptCount = if ($analysis.extracted_concepts) { $analysis.extracted_concepts.Count } else { 0 }
                        $fileInfo.AnalysisId = $analysis.analysis_date
                        break
                    }
                }
            }
        }
        
        $results += New-Object PSObject -Property $fileInfo
    }
    
    return $results
}

function Handle-ReprocessAllFiles {
    param([string]$claseId, [string]$tema, [array]$existingFiles)
    
    Write-Host ""
    Write-Host "🔄 REPROCESANDO TODOS LOS ARCHIVOS" -ForegroundColor Cyan
    Write-Host "=================================" -ForegroundColor Cyan
    Write-Host "Se reprocesaran $($existingFiles.Count) archivos existentes" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "ATENCION: Esto creara nuevos analisis adicionales." -ForegroundColor Yellow
    Write-Host "Los analisis anteriores se mantendran como historial." -ForegroundColor Gray
    Write-Host ""
    Write-Host "Continuar con el reprocesamiento? [S/n]: " -NoNewline -ForegroundColor Yellow
    $confirm = Read-Host
    
    if ($confirm -ne "" -and $confirm.ToLower() -ne "s") {
        Write-Host "Reprocesamiento cancelado." -ForegroundColor Yellow
        return
    }
    
    $processedCount = 0
    $errorCount = 0
    
    foreach ($file in $existingFiles) {
        Write-Host ""
        Write-Host "Reprocesando: $($file.Name)..." -ForegroundColor Yellow
        
        try {
            $output = & ".\scripts\content-analyzer.ps1" load $claseId $file.FullPath $tema 2>&1
            
            if ($LASTEXITCODE -eq 0) {
                Write-Host $output
                $processedCount++
            } else {
                Write-Host "Error reprocesando archivo:" -ForegroundColor Red
                Write-Host $output -ForegroundColor Red
                $errorCount++
            }
        }
        catch {
            Write-Host "Error reprocesando $($file.Name): $_" -ForegroundColor Red
            $errorCount++
        }
    }
    
    Write-Host ""
    Write-Host "=== REPROCESAMIENTO COMPLETADO ===" -ForegroundColor Green
    Write-Host "Archivos reprocesados: $processedCount" -ForegroundColor Cyan
    Write-Host "Errores: $errorCount" -ForegroundColor Red
    Write-Host "Total archivos: $($existingFiles.Count)" -ForegroundColor White
    Write-Host "==================================" -ForegroundColor Green
    
    Show-NextSteps "Revisa los resultados del reprocesamiento y la documentacion generada."
}

function Handle-ProcessPendingFiles {
    param([string]$claseId, [string]$tema, [array]$existingFiles)
    
    $pendingFiles = $existingFiles | Where-Object { -not $_.IsProcessed }
    
    if ($pendingFiles.Count -eq 0) {
        Write-Host ""
        Write-Host "✅ TODOS LOS ARCHIVOS YA FUERON PROCESADOS" -ForegroundColor Green
        Write-Host "No hay archivos pendientes de procesamiento." -ForegroundColor Gray
        Write-Host ""
        Write-Host "Opciones disponibles:" -ForegroundColor Yellow
        Write-Host "1. Reprocesar archivos existentes (opcion 1)" -ForegroundColor White
        Write-Host "2. Agregar nuevos archivos (opcion 3)" -ForegroundColor White
        Write-Host "3. Ver historial detallado (opcion 4)" -ForegroundColor White
        return
    }
    
    Write-Host ""
    Write-Host "📋 PROCESANDO ARCHIVOS PENDIENTES" -ForegroundColor Cyan
    Write-Host "=================================" -ForegroundColor Cyan
    Write-Host "Archivos pendientes: $($pendingFiles.Count)" -ForegroundColor Yellow
    
    foreach ($file in $pendingFiles) {
        Write-Host " - $($file.Name) ($($file.Size) KB)" -ForegroundColor White
    }
    
    Write-Host ""
    Write-Host "Proceder con el procesamiento? [S/n]: " -NoNewline -ForegroundColor Yellow
    $confirm = Read-Host
    
    if ($confirm -ne "" -and $confirm.ToLower() -ne "s") {
        Write-Host "Procesamiento cancelado." -ForegroundColor Yellow
        return
    }
    
    $processedCount = 0
    $errorCount = 0
    
    foreach ($file in $pendingFiles) {
        Write-Host ""
        Write-Host "Procesando: $($file.Name)..." -ForegroundColor Yellow
        
        try {
            $output = & ".\scripts\content-analyzer.ps1" load $claseId $file.FullPath $tema 2>&1
            
            if ($LASTEXITCODE -eq 0) {
                Write-Host $output
                $processedCount++
            } else {
                Write-Host "Error procesando archivo:" -ForegroundColor Red
                Write-Host $output -ForegroundColor Red
                $errorCount++
            }
        }
        catch {
            Write-Host "Error procesando $($file.Name): $_" -ForegroundColor Red
            $errorCount++
        }
    }
    
    Write-Host ""
    Write-Host "=== PROCESAMIENTO COMPLETADO ===" -ForegroundColor Green
    Write-Host "Archivos procesados: $processedCount" -ForegroundColor Cyan
    Write-Host "Errores: $errorCount" -ForegroundColor Red
    Write-Host "Total archivos pendientes: $($pendingFiles.Count)" -ForegroundColor White
    Write-Host "================================" -ForegroundColor Green
    
    Show-NextSteps "Revisa los resultados del procesamiento y la documentacion generada."
}

function Show-ProcessingHistory {
    param([string]$claseId, [array]$existingFiles)
    
    Write-Host ""
    Write-Host "📚 HISTORIAL DETALLADO DE PROCESAMIENTOS" -ForegroundColor Cyan
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "Clase: $claseId" -ForegroundColor Green
    Write-Host ""
    
    # Leer datos completos del tracker
    $trackingFile = Join-Path $rootPath "data\tracking.json"
    if (-not (Test-Path $trackingFile)) {
        Write-Host "No se encontró archivo de historial (data\tracking.json)" -ForegroundColor Red
        return
    }
    
    try {
        $trackingData = Get-Content $trackingFile -Raw | ConvertFrom-Json
        
        if (-not $trackingData.sessions -or -not $trackingData.sessions.$claseId) {
            Write-Host "No se encontró información de la clase $claseId en el historial" -ForegroundColor Yellow
            return
        }
        
        $session = $trackingData.sessions.$claseId
        
        Write-Host "INFORMACIÓN DE LA CLASE:" -ForegroundColor Yellow
        Write-Host "Título: $($session.title)" -ForegroundColor White
        Write-Host "Módulo: $($session.module)" -ForegroundColor White
        Write-Host "Estado: $($session.status)" -ForegroundColor White
        Write-Host "Fecha creación: $($session.creation_date)" -ForegroundColor White
        Write-Host ""
        
        if ($session.content_analysis -and $session.content_analysis.Count -gt 0) {
            Write-Host "HISTORIAL DE ANÁLISIS:" -ForegroundColor Yellow
            
            for ($i = 0; $i -lt $session.content_analysis.Count; $i++) {
                $analysis = $session.content_analysis[$i]
                $fileName = Split-Path $analysis.content_source -Leaf
                $analysisDate = [DateTime]::Parse($analysis.analysis_date).ToString("dd/MM/yyyy HH:mm")
                
                Write-Host ""
                Write-Host "Análisis #$($i + 1):" -ForegroundColor Cyan
                Write-Host " Archivo: $fileName" -ForegroundColor White
                Write-Host " Fecha: $analysisDate" -ForegroundColor White
                Write-Host " Conceptos extraídos: $($analysis.extracted_concepts.Count)" -ForegroundColor White
                Write-Host " Temas sugeridos: $($analysis.suggested_topics.Count)" -ForegroundColor White
                Write-Host " Laboratorios sugeridos: $($analysis.lab_suggestions.Count)" -ForegroundColor White
                
                if ($analysis.extracted_concepts.Count -gt 0) {
                    Write-Host " Conceptos principales:" -ForegroundColor Gray
                    for ($j = 0; $j -lt [Math]::Min(3, $analysis.extracted_concepts.Count); $j++) {
                        $concept = $analysis.extracted_concepts[$j]
                        Write-Host "  - $($concept.concept) ($($concept.frequency) menciones)" -ForegroundColor Gray
                    }
                }
            }
        } else {
            Write-Host "No se encontraron análisis previos para esta clase." -ForegroundColor Yellow
        }
        
        Write-Host ""
        Write-Host "ARCHIVOS FÍSICOS ACTUALES:" -ForegroundColor Yellow
        foreach ($file in $existingFiles) {
            $status = if ($file.IsProcessed) { "✅" } else { "⏳" }
            Write-Host " $status $($file.Name) ($($file.Size) KB)" -ForegroundColor White
            if ($file.IsProcessed) {
                $processedDate = [DateTime]::Parse($file.ProcessedDate).ToString("dd/MM/yyyy HH:mm")
                Write-Host "    Procesado: $processedDate" -ForegroundColor Gray
            }
        }
        
    }
    catch {
        Write-Host "Error leyendo historial: $_" -ForegroundColor Red
    }
    
    Write-Host ""
    Write-Host "Presiona [Enter] para continuar..." -ForegroundColor Green
    Read-Host
}

function Handle-CleanAndRestart {
    param([string]$claseId, [string]$tema, [string]$targetPath)
    
    Write-Host ""
    Write-Host "🧹 LIMPIAR Y EMPEZAR DE NUEVO" -ForegroundColor Red
    Write-Host "=============================" -ForegroundColor Red
    Write-Host "ADVERTENCIA: Esta acción eliminará:" -ForegroundColor Yellow
    Write-Host "- Todos los archivos del directorio de carga" -ForegroundColor White
    Write-Host "- Todo el historial de análisis de esta clase" -ForegroundColor White
    Write-Host "- La documentación generada previamente" -ForegroundColor White
    Write-Host ""
    Write-Host "Esta acción NO SE PUEDE DESHACER." -ForegroundColor Red
    Write-Host ""
    Write-Host "¿Estás seguro de que quieres continuar? Escribe 'CONFIRMAR' para proceder: " -NoNewline -ForegroundColor Red
    $confirmation = Read-Host
    
    if ($confirmation -ne "CONFIRMAR") {
        Write-Host "Operación cancelada." -ForegroundColor Green
        return
    }
    
    try {
        # Limpiar archivos físicos
        $files = Get-ChildItem $targetPath -File -ErrorAction SilentlyContinue
        foreach ($file in $files) {
            Remove-Item $file.FullName -Force
            Write-Host "Eliminado: $($file.Name)" -ForegroundColor Yellow
        }
        
        # Limpiar historial en data\tracking.json
        $trackingFile = Join-Path $rootPath "data\tracking.json"
        if (Test-Path $trackingFile) {
            $trackingData = Get-Content $trackingFile -Raw | ConvertFrom-Json
            
            if ($trackingData.sessions -and $trackingData.sessions.$claseId) {
                # Eliminar análisis pero mantener estructura básica de la sesión
                $session = $trackingData.sessions.$claseId
                $session.content_analysis = @()
                $session.topics_pending = @()
                $session.status = "pending"
                $session.completion_percentage = 0
                
                # Guardar cambios
                $trackingData | ConvertTo-Json -Depth 10 | Set-Content $trackingFile -Encoding UTF8
                Write-Host "Historial de análisis limpiado." -ForegroundColor Yellow
            }
        }
        
        # Limpiar documentación generada
        $classDir = Join-Path $rootPath "clases\$claseId"
        $notesFile = Join-Path $classDir "notas_generadas.md"
        if (Test-Path $notesFile) {
            Remove-Item $notesFile -Force
            Write-Host "Documentación generada eliminada." -ForegroundColor Yellow
        }
        
        Write-Host ""
        Write-Host "LIMPIEZA COMPLETADA" -ForegroundColor Green
        Write-Host "El sistema está listo para empezar de nuevo." -ForegroundColor Green
        Write-Host ""
        
        # Reiniciar el proceso
        Handle-LoadContent-WithClass $claseId $tema
        
    }
    catch {
        Write-Host "Error durante la limpieza: $_" -ForegroundColor Red
    }
}

# Instrucciones de Prueba del Sistema

## Preparación del Entorno de Pruebas

### 1. Validación Inicial
Antes de hacer cualquier prueba, valida que todo esté configurado:

```powershell
# Ejecutar desde la carpeta raíz del proyecto
.\scripts\validate-environment.ps1
```

**Resultado esperado:** ✅ VALIDACIÓN EXITOSA!

### 2. Verificar Prerrequisitos
- **Python 3.7+** instalado y en PATH
- **PowerShell 5.1+** (Windows) o PowerShell Core
- **Política de ejecución** configurada: `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser`

## Secuencia de Pruebas Recomendada

### PRUEBA 1: Demostración Completa
```powershell
# Demostración automática (5-10 minutos)
.\scripts\demo-system.ps1 -AutoRun

# O demostración interactiva paso a paso
.\scripts\demo-system.ps1 -Interactive
```

**Qué hace:**
- Muestra todas las funcionalidades principales
- Genera archivos de ejemplo
- Crea documentación automática
- Actualiza dashboard

### PRUEBA 2: Suite de Pruebas Completa
```powershell
# Ejecutar todas las pruebas automatizadas
.\scripts\run-tests.ps1 -RunAll
```

**Qué prueba:**
- ✅ Funcionalidades básicas (start/end/status)
- ✅ Análisis de contenido
- ✅ Integración PowerShell
- ✅ Integridad de datos

### PRUEBA 3: Pruebas Específicas por Componente

#### Pruebas Básicas
```powershell
.\scripts\run-tests.ps1 -TestBasic
```

#### Pruebas de Análisis
```powershell
.\scripts\run-tests.ps1 -TestAnalysis
```

#### Pruebas de Integración
```powershell
.\scripts\run-tests.ps1 -TestIntegration
```

## Pruebas Manuales Detalladas

### ESCENARIO 1: Usuario Nuevo - Primera Vez
```powershell
# 1. Ver estado inicial
.\scripts\content-analyzer.ps1 status

# 2. Ver detalles de una clase
.\scripts\content-analyzer.ps1 details clase-01

# 3. Iniciar primera sesión
.\scripts\content-analyzer.ps1 start clase-01

# 4. Esperar unos segundos y finalizar
.\scripts\content-analyzer.ps1 end clase-01

# 5. Ver progreso actualizado
.\scripts\content-analyzer.ps1 status
```

### ESCENARIO 2: Cargar Documentación Anterior
```powershell
# 1. Usar archivo de ejemplo
$archivoEjemplo = "ejemplos\clase-01-contenido.txt"

# 2. Analizar contenido
.\scripts\content-analyzer.ps1 analyze clase-02 $archivoEjemplo

# 3. Cargar clase completa (genera documentación)
.\scripts\content-analyzer.ps1 load clase-03 $archivoEjemplo

# 4. Verificar archivos generados
Get-ChildItem "clases\clase-03" -Recurse

# 5. Ver contenido de la documentación generada
Get-Content "clases\clase-03\notas_generadas.md" | Select-Object -First 20
```

### ESCENARIO 3: Gestión de Dashboard
```powershell
# 1. Generar dashboard inicial
.\scripts\generate-dashboard.ps1

# 2. Ver dashboard
Get-Content "dashboard.md" | Select-Object -First 30

# 3. Hacer algunos cambios (cargar clases, completar sesiones)
.\scripts\content-analyzer.ps1 start clase-01
Start-Sleep -Seconds 5
.\scripts\content-analyzer.ps1 end clase-01

# 4. Regenerar dashboard
.\scripts\generate-dashboard.ps1

# 5. Comparar cambios
Get-Content "dashboard.md" | Select-String "Clases completadas"
```

## Casos de Prueba Específicos

### CASO A: Análisis de Contenido Real
```powershell
# Crear archivo de prueba con contenido AWS real
$contenidoPrueba = @"
# Introducción a Amazon EC2

Amazon Elastic Compute Cloud (Amazon EC2) proporciona capacidad de computación escalable en la nube de Amazon Web Services (AWS).

## Tipos de Instancias
- t2.micro: Instancia de uso general
- m5.large: Instancia balanceada
- c5.xlarge: Optimizada para computación

## Configuración de Security Groups
1. Crear nuevo Security Group
2. Configurar reglas de entrada (puerto 22 para SSH)
3. Configurar reglas de salida
4. Asignar a la instancia EC2

## Laboratorio Práctico
Paso 1: Acceder a la consola de AWS
Paso 2: Navegar a EC2 Dashboard  
Paso 3: Lanzar nueva instancia
Paso 4: Seleccionar AMI
Paso 5: Configurar detalles de instancia
"@

# Guardar en archivo temporal
$contenidoPrueba | Out-File "temp-contenido.txt" -Encoding UTF8

# Analizar contenido
.\scripts\content-analyzer.ps1 analyze clase-05 "temp-contenido.txt"

# Generar documentación
.\scripts\content-analyzer.ps1 generate clase-05

# Verificar resultados
Get-Content "clases\clase-05\notas_generadas.md"

# Limpiar
Remove-Item "temp-contenido.txt"
```

### CASO B: Flujo Completo de Clase
```powershell
$claseId = "clase-test"

# 1. Iniciar sesión
.\scripts\content-analyzer.ps1 start $claseId

# 2. Simular tiempo de estudio
Write-Host "Simulando 30 segundos de clase..."
Start-Sleep -Seconds 30

# 3. Cargar contenido durante la sesión
.\scripts\content-analyzer.ps1 analyze $claseId "ejemplos\clase-01-contenido.txt"

# 4. Finalizar sesión
.\scripts\content-analyzer.ps1 end $claseId

# 5. Generar documentación final
.\scripts\content-analyzer.ps1 generate $claseId

# 6. Ver detalles completos
.\scripts\content-analyzer.ps1 details $claseId

# 7. Actualizar dashboard
.\scripts\generate-dashboard.ps1
```

## Verificación de Resultados

### Archivos que Deben Generarse
Después de las pruebas, verifica que existan:

```powershell
# Estructura esperada
$archivosEsperados = @(
    "tracking.json",
    "dashboard.md", 
    "clases\clase-03\notas_generadas.md",
    "clases\clase-04\notas_generadas.md"
)

foreach ($archivo in $archivosEsperados) {
    if (Test-Path $archivo) {
        Write-Host "✅ $archivo" -ForegroundColor Green
    } else {
        Write-Host "❌ $archivo" -ForegroundColor Red
    }
}
```

### Validación de Datos
```powershell
# Verificar que tracking.json tenga datos actualizados
$tracking = Get-Content "tracking.json" | ConvertFrom-Json

# Debe tener sesiones con análisis
$sesionesConAnalisis = 0
$tracking.sessions.PSObject.Properties | ForEach-Object {
    if ($_.Value.content_analysis) {
        $sesionesConAnalisis++
    }
}

Write-Host "Sesiones con análisis: $sesionesConAnalisis" -ForegroundColor Cyan

# Debe tener tiempo registrado > 0
$tiempoTotal = 0
$tracking.sessions.PSObject.Properties | ForEach-Object {
    $tiempoTotal += $_.Value.duration_minutes
}

Write-Host "Tiempo total registrado: $([math]::Round($tiempoTotal, 1)) minutos" -ForegroundColor Cyan
```

## Limpieza Post-Pruebas

### Limpiar Datos de Prueba
```powershell
# Ejecutar limpieza automática
.\scripts\run-tests.ps1 -Cleanup

# O limpieza manual
if (Test-Path "clases\clase-03") { Remove-Item "clases\clase-03" -Recurse -Force }
if (Test-Path "clases\clase-04") { Remove-Item "clases\clase-04" -Recurse -Force }
if (Test-Path "clases\clase-05") { Remove-Item "clases\clase-05" -Recurse -Force }
if (Test-Path "clases\clase-test") { Remove-Item "clases\clase-test" -Recurse -Force }
```

### Backup de Configuración Original
```powershell
# Antes de las pruebas
Copy-Item "tracking.json" "tracking_original.json"

# Después de las pruebas (si quieres restaurar)
Copy-Item "tracking_original.json" "tracking.json"
```

## Criterios de Éxito

### ✅ El sistema pasa todas las pruebas si:
1. **Validación de entorno** es exitosa
2. **Demostración automática** se ejecuta sin errores
3. **Suite de pruebas** muestra todos los ✅
4. **Análisis de contenido** genera documentación estructurada
5. **Dashboard** se actualiza con datos reales
6. **Persistencia** mantiene datos entre ejecuciones
7. **Scripts PowerShell** funcionan correctamente

### ❌ Investigar si encuentras:
- Errores de "Clase no encontrada"
- Archivos de documentación vacíos
- Dashboard sin datos actualizados
- Errores de permisos de archivos
- Scripts que no ejecutan

---

**¡El sistema está listo para crear el repositorio cuando todas las pruebas pasen exitosamente!**

# Acceso Rapido al Menu Principal
# Ejecutar: .\menu.ps1

Write-Host "Iniciando sistema de gestion Bootcamp AWS..." -ForegroundColor Green
Write-Host ""

# Verificar que estamos en el directorio correcto
if (-not (Test-Path "scripts\menu-principal.ps1")) {
    Write-Host "Error: No se encuentra el sistema de menu." -ForegroundColor Red
    Write-Host "Asegurate de ejecutar este script desde la carpeta raiz del proyecto." -ForegroundColor Yellow
    exit 1
}

# Ejecutar el menu principal
& ".\scripts\menu-principal.ps1"

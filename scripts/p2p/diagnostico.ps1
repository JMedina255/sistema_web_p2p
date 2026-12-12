# Comprueba herramientas, configuracion local, puertos y salud de la BD.
[CmdletBinding()]
param()

. (Join-Path $PSScriptRoot 'comun.ps1')

$tools = Get-P2PTools
$checks = [ordered]@{
    'Git para Windows' = [bool]$tools.Git
    'Python 3.13' = [bool]$tools.Python
    'Node.js compatible y npm' = [bool]($tools.NodeOk -and $tools.Npm)
    'Dependencias backend (requirements.txt)' = Test-P2PBackendDependencies
    'Dependencias frontend y Vite local' = Test-P2PFrontendDependencies $tools.Npm
    'aplicacion/backend/.env' = Test-Path -LiteralPath (Join-Path $P2PBackend '.env') -PathType Leaf
}
foreach ($check in $checks.GetEnumerator()) {
    if ($check.Value) { Write-Host "OK  $($check.Key)" }
    else { Write-Warning "Falta o no es valido: $($check.Key)." }
}
if (Test-Path -LiteralPath (Join-Path $P2PFrontend '.env') -PathType Leaf) {
    Write-Host 'OK  aplicacion/frontend/.env'
} else {
    Write-Host 'INFO  aplicacion/frontend/.env ausente (opcional con la configuracion predeterminada).'
}

$ports = @(Get-P2POccupiedPorts)
foreach ($port in @(8000, 5173)) {
    $state = if ($port -in $ports) { 'en uso' } else { 'libre' }
    Write-Host "TCP ${port}: $state"
}

$dbFailed = $false
if (8000 -in $ports -and (Get-P2PHttpStatus $P2PHealth -Backend) -eq 200) {
    Write-Host 'OK  Backend P2P responde.'
    switch (Get-P2PHttpStatus "$P2PHealth/db" -TimeoutSeconds 12 -Database) {
        200 { Write-Host 'OK  PostgreSQL/Supabase responde al chequeo SELECT 1.' }
        404 {
            Write-Host 'INFO  El modo activo no ofrece la comprobacion de BD.'
        }
        503 {
            Write-Warning 'El backend respondio HTTP 503 al comprobar PostgreSQL/Supabase.'
            $dbFailed = $true
        }
        default {
            Write-Warning 'No se pudo confirmar la conexion a PostgreSQL/Supabase.'
            $dbFailed = $true
        }
    }
} else {
    Write-Host 'INFO  BD sin verificar. Ejecuta diagnostico.ps1 con el backend P2P disponible.'
}
if ($dbFailed -or $checks.Values -contains $false) { exit 1 }

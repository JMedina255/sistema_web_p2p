# Detiene los procesos iniciados por start.ps1 para este clon.
[CmdletBinding()]
param()

. (Join-Path $PSScriptRoot 'comun.ps1')

Invoke-P2PLocked {
    Stop-P2PManagedServices
    Write-Host 'No quedan servicios administrados por este clon.'
}

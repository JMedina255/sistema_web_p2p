# Inicia el backend y el Vite local en los puertos fijos.
[CmdletBinding()]
param()

. (Join-Path $PSScriptRoot 'comun.ps1')

Invoke-P2PLocked {
    $active = @(Read-P2PProcesses | Where-Object { Get-P2PProcess $_ })
    if ($active.Count) {
        if ($active.Count -eq 2 -and (Get-P2PHttpStatus $P2PHealth -Backend) -eq 200 -and
            (Get-P2PHttpStatus $P2PWeb) -eq 200) {
            Write-Host "Servicios activos en $P2PHealth y $P2PWeb"
            return
        }
        throw 'Quedaron servicios de un arranque anterior. Ejecuta stop.ps1 antes de reintentar.'
    }
    Assert-P2PPortsFree
    if (-not (Test-Path -LiteralPath (Join-Path $P2PBackend '.env') -PathType Leaf)) {
        throw 'Falta aplicacion/backend/.env. Consulta GUIA_PORTABILIDAD.md.'
    }
    $tools = Get-P2PTools
    if (-not ($tools.NodeOk -and $tools.Npm) -or -not (Test-P2PBackendDependencies) -or
        -not (Test-P2PFrontendDependencies $tools.Npm)) {
        throw 'Faltan herramientas o dependencias validas. Ejecuta diagnostico.ps1 y setup.ps1.'
    }
    Save-P2PProcesses @()

    try {
        # Las sesiones locales no deben disparar la evaluacion automatica en la BD configurada.
        $previous = [Environment]::GetEnvironmentVariable('ENABLE_BACKGROUND_SCHEDULER', 'Process')
        try {
            $env:ENABLE_BACKGROUND_SCHEDULER = 'false'
            $backend = Start-P2PService 'Backend' $P2PPython '-m uvicorn app.main:app --host 127.0.0.1 --port 8000' $P2PBackend
        } finally {
            [Environment]::SetEnvironmentVariable('ENABLE_BACKGROUND_SCHEDULER', $previous, 'Process')
        }
        Wait-P2PService $backend $P2PHealth -Backend
        $frontend = Start-P2PService 'Frontend' $tools.Node.Source "$P2PVite --host localhost --port 5173 --strictPort" $P2PFrontend
        Wait-P2PService $frontend $P2PWeb
        Write-Host "Backend listo en $P2PHealth"
        Write-Host "Frontend listo en $P2PWeb"
    } catch {
        Stop-P2PManagedServices
        throw
    }
}

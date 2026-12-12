# Instala las dependencias declaradas para este clon.
[CmdletBinding()]
param()

. (Join-Path $PSScriptRoot 'comun.ps1')

Invoke-P2PLocked {
    $tools = Get-P2PTools
    $missing = @()
    if (-not $tools.Git) { $missing += 'Git para Windows' }
    if (-not $tools.Python) { $missing += 'Python 3.13' }
    if (-not ($tools.NodeOk -and $tools.Npm)) { $missing += 'Node.js 22.13+ (rama 22) o 24+, con npm' }
    if ($missing.Count) { throw "Instala o agrega al PATH: $($missing -join ', ')." }

    if ((Test-Path -LiteralPath $P2PVenv) -or (Test-Path -LiteralPath (Join-Path $P2PFrontend 'node_modules'))) {
        Assert-P2PPortsFree
    }
    $requirements = Join-Path $P2PBackend 'requirements.txt'
    foreach ($manifest in @($requirements, (Join-Path $P2PFrontend 'package-lock.json'),
            (Join-Path $P2PFrontend 'package.json'))) {
        if (-not (Test-Path -LiteralPath $manifest -PathType Leaf)) {
            throw "Falta el manifiesto $(Split-Path -Leaf $manifest)."
        }
    }

    if (-not (Test-Path -LiteralPath $P2PVenv)) {
        $pythonArgs = $tools.PythonArgs
        & $tools.Python @pythonArgs -m venv $P2PVenv *> $null
        if ($LASTEXITCODE -ne 0) { throw 'No se pudo crear el entorno virtual del backend.' }
    }
    if (-not (Test-Path -LiteralPath $P2PPython -PathType Leaf)) {
        throw 'El .venv existente no es utilizable. Apartalo y vuelve a ejecutar setup.ps1.'
    }
    $version = & $P2PPython --version 2>$null
    if ($LASTEXITCODE -ne 0 -or "$version" -notmatch '^Python 3\.13\.') {
        throw 'El .venv existente no ejecuta Python 3.13. Apartalo y vuelve a ejecutar setup.ps1.'
    }

    Write-Host 'Instalando dependencias de Python desde requirements.txt...'
    & $P2PPython -m pip --disable-pip-version-check install --no-input -r $requirements *> $null
    if ($LASTEXITCODE -ne 0) { throw 'pip no pudo instalar requirements.txt. Revisa el acceso al indice y las versiones declaradas.' }
    if (-not (Test-P2PBackendDependencies)) { throw 'El entorno de Python instalado no supera la comprobacion de dependencias.' }

    Write-Host 'Instalando dependencias de Node.js desde package-lock.json...'
    Push-Location $P2PFrontend
    try {
        & $tools.Npm.Source ci --include=dev --no-audit --no-fund --logs-max=0 *> $null
        if ($LASTEXITCODE -ne 0) { throw 'npm ci fallo. Revisa el acceso al registro y la coherencia de package.json con package-lock.json.' }
    } finally {
        Pop-Location
    }
    if (-not (Test-P2PFrontendDependencies $tools.Npm)) { throw 'El arbol de dependencias de Node.js instalado no es valido.' }

    foreach ($directory in @($P2PBackend, $P2PFrontend)) {
        if (-not (Test-Path -LiteralPath (Join-Path $directory '.env') -PathType Leaf)) {
            Write-Warning "Falta aplicacion/$(Split-Path -Leaf $directory)/.env. Consulta GUIA_PORTABILIDAD.md."
        }
    }
    Write-Host 'Dependencias listas. Ejecuta diagnostico.ps1 para revisar la configuracion local.'
}

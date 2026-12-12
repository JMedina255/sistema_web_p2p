# Funciones compartidas por los comandos operativos de Windows.
$ErrorActionPreference = 'Stop'
$P2PRoot = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path
$P2PBackend = Join-Path $P2PRoot 'aplicacion/backend'
$P2PFrontend = Join-Path $P2PRoot 'aplicacion/frontend'
$P2PVenv = Join-Path $P2PBackend '.venv'
$P2PPython = Join-Path $P2PVenv 'Scripts/python.exe'
$P2PVite = 'node_modules/vite/bin/vite.js'
$P2PHealth = 'http://127.0.0.1:8000/api/v1/health'
$P2PWeb = 'http://localhost:5173/'

$sha = [Security.Cryptography.SHA256]::Create()
try {
    $P2PId = [BitConverter]::ToString(
        $sha.ComputeHash([Text.Encoding]::UTF8.GetBytes($P2PRoot.ToUpperInvariant()))
    ).Replace('-', '')
} finally {
    $sha.Dispose()
}
$P2PStateDir = Join-Path $env:LOCALAPPDATA "SistemaWebP2P/$P2PId"
$P2PStateFile = Join-Path $P2PStateDir 'procesos.json'

function Invoke-P2PLocked {
    param([scriptblock]$Action)

    $mutex = New-Object Threading.Mutex($false, "Local\SistemaWebP2P-$P2PId")
    $locked = $false
    try {
        try {
            $locked = $mutex.WaitOne(0)
        } catch [Threading.AbandonedMutexException] {
            $locked = $true
        }
        if (-not $locked) { throw 'Ya hay otro comando operativo ejecutandose en este clon.' }
        & $Action
    } finally {
        if ($locked) { $mutex.ReleaseMutex() }
        $mutex.Dispose()
    }
}

function Get-P2PTools {
    $git = Get-Command git.exe -ErrorAction SilentlyContinue
    $py = Get-Command py.exe -ErrorAction SilentlyContinue
    $python = Get-Command python.exe -ErrorAction SilentlyContinue
    $node = Get-Command node.exe -ErrorAction SilentlyContinue
    $npm = Get-Command npm.cmd -ErrorAction SilentlyContinue
    $pythonPath = $null
    $pythonArgs = @()
    $pythonVersion = $null
    if ($py -and $py.Source -notlike '*\WindowsApps\*') {
        $pythonVersion = & $py.Source -3.13 --version 2>$null
        if ($LASTEXITCODE -eq 0 -and "$pythonVersion" -match '^Python 3\.13\.') {
            $pythonPath = $py.Source
            $pythonArgs = @('-3.13')
        }
    }
    if (-not $pythonPath -and $python -and $python.Source -notlike '*\WindowsApps\*') {
        $pythonVersion = & $python.Source --version 2>$null
        if ($LASTEXITCODE -eq 0 -and "$pythonVersion" -match '^Python 3\.13\.') {
            $pythonPath = $python.Source
        }
    }
    $nodeVersion = $null
    if ($node) {
        $versionText = & $node.Source --version 2>$null
        if ($LASTEXITCODE -eq 0 -and "$versionText" -match '^v(\d+\.\d+\.\d+)$') {
            $nodeVersion = [version]$Matches[1]
        }
    }
    $nodeOk = $nodeVersion -and (
        ($nodeVersion.Major -eq 22 -and $nodeVersion -ge [version]'22.13.0') -or
        $nodeVersion.Major -ge 24
    )
    [pscustomobject]@{
        Git = $git
        Python = $pythonPath
        PythonArgs = $pythonArgs
        PythonVersion = $pythonVersion
        Node = $node
        NodeVersion = $nodeVersion
        Npm = $npm
        NodeOk = $nodeOk
    }
}

function Test-P2PBackendDependencies {
    if (-not (Test-Path -LiteralPath $P2PPython -PathType Leaf)) { return $false }
    $version = & $P2PPython --version 2>$null
    if ($LASTEXITCODE -ne 0 -or "$version" -notmatch '^Python 3\.13\.') { return $false }
    & $P2PPython -m pip --disable-pip-version-check check *> $null
    if ($LASTEXITCODE -ne 0) { return $false }
    $requirements = Join-Path $P2PBackend 'requirements.txt'
    & $P2PPython -m pip --disable-pip-version-check install --dry-run --no-index --no-input -r $requirements *> $null
    return ($LASTEXITCODE -eq 0)
}

function Test-P2PFrontendDependencies {
    param($Npm)

    if (-not $Npm -or -not (Test-Path -LiteralPath (Join-Path $P2PFrontend $P2PVite) -PathType Leaf)) {
        return $false
    }
    Push-Location $P2PFrontend
    try {
        & $Npm.Source ls --all --include=dev --offline --loglevel=silent --logs-max=0 *> $null
        return ($LASTEXITCODE -eq 0)
    } finally {
        Pop-Location
    }
}

function Get-P2POccupiedPorts {
    $lines = & netstat.exe -ano 2>$null
    if ($LASTEXITCODE -ne 0) { throw 'Windows no pudo consultar los puertos TCP.' }
    foreach ($line in $lines) {
        # Un socket en escucha tiene puerto remoto 0. Los nombres de estado dependen del idioma.
        if ($line -match '^\s*TCP\s+\S+:(8000|5173)\s+(?:0\.0\.0\.0|\[::\]):0\s+\S+\s+\d+\s*$') {
            [int]$Matches[1]
        }
    }
}

function Assert-P2PPortsFree {
    $ports = @(Get-P2POccupiedPorts | Sort-Object -Unique)
    if ($ports.Count) {
        throw "Puertos TCP en uso ($($ports -join ', ')). Se conservaron los procesos existentes."
    }
}

function Read-P2PProcesses {
    if (Test-Path -LiteralPath $P2PStateFile -PathType Leaf) {
        $entries = Get-Content -LiteralPath $P2PStateFile -Raw | ConvertFrom-Json
        foreach ($entry in $entries) { $entry }
    }
}

function Save-P2PProcesses {
    param([AllowEmptyCollection()][array]$Entries)

    if (-not $Entries.Count) {
        if (Test-Path -LiteralPath $P2PStateFile) { Remove-Item -LiteralPath $P2PStateFile }
        return
    }
    [void][IO.Directory]::CreateDirectory($P2PStateDir)
    $temp = Join-Path $P2PStateDir ([guid]::NewGuid().ToString())
    try {
        [IO.File]::WriteAllText($temp, (ConvertTo-Json -InputObject $Entries -Compress))
        if (Test-Path -LiteralPath $P2PStateFile) {
            [IO.File]::Replace($temp, $P2PStateFile, [System.Management.Automation.Language.NullString]::Value)
        } else {
            [IO.File]::Move($temp, $P2PStateFile)
        }
    } finally {
        if (Test-Path -LiteralPath $temp) { Remove-Item -LiteralPath $temp }
    }
}

function Get-P2PProcess {
    param($Entry)

    $process = Get-Process -Id $Entry.Id -ErrorAction SilentlyContinue
    if ($process -and -not $process.HasExited -and
        $process.StartTime.ToUniversalTime().Ticks.ToString() -eq $Entry.Started) {
        $process
    }
}

function Start-P2PService {
    param([string]$Role, [string]$Executable, [string]$Arguments, [string]$Directory)

    $process = Start-Process -FilePath $Executable -ArgumentList $Arguments -WorkingDirectory $Directory -WindowStyle Hidden -PassThru
    $entry = [pscustomobject]@{
        Role = $Role
        Id = $process.Id
        Started = $process.StartTime.ToUniversalTime().Ticks.ToString()
    }
    try {
        Save-P2PProcesses (@(Read-P2PProcesses) + $entry)
    } catch {
        Stop-P2PProcessTree $entry
        throw
    }
    return $entry
}

function Stop-P2PProcessTree {
    param($Entry)

    $process = Get-P2PProcess $Entry
    if (-not $process) { return }
    # El lanzador de Python de un venv de Windows puede tener un proceso hijo.
    & taskkill.exe /PID $process.Id /T /F *> $null
    if (-not $process.WaitForExit(3000)) {
        throw "No se pudo detener $($Entry.Role) (PID $($process.Id))."
    }
}

function Stop-P2PManagedServices {
    $remaining = @()
    $entries = @(Read-P2PProcesses)
    [array]::Reverse($entries)
    foreach ($entry in $entries) {
        try {
            Stop-P2PProcessTree $entry
        } catch {
            $remaining += $entry
        }
    }
    Save-P2PProcesses $remaining
    if ($remaining.Count) { throw 'Quedaron procesos administrados activos. Ejecuta stop.ps1 nuevamente.' }
}

function Get-P2PHttpStatus {
    param([string]$Url, [int]$TimeoutSeconds = 2, [switch]$Backend, [switch]$Database)

    Add-Type -AssemblyName System.Net.Http
    $handler = New-Object Net.Http.HttpClientHandler
    $handler.AllowAutoRedirect = $false
    $handler.UseProxy = $false
    $client = New-Object Net.Http.HttpClient($handler)
    $client.Timeout = [TimeSpan]::FromSeconds($TimeoutSeconds)
    $response = $null
    try {
        $response = $client.GetAsync($Url).GetAwaiter().GetResult()
        $status = [int]$response.StatusCode
        if ($status -eq 200 -and ($Backend -or $Database)) {
            $payload = $response.Content.ReadAsStringAsync().GetAwaiter().GetResult() | ConvertFrom-Json
            if ($Backend -and ($payload.service -ne 'backend' -or $payload.status -ne 'ok')) { return 0 }
            if ($Database -and $payload.database -ne 'connected') { return 0 }
        }
        return $status
    } catch {
        return 0
    } finally {
        if ($response) { $response.Dispose() }
        $client.Dispose()
    }
}

function Wait-P2PService {
    param($Entry, [string]$Url, [switch]$Backend)

    $deadline = [DateTime]::UtcNow.AddSeconds(30)
    do {
        if (-not (Get-P2PProcess $Entry)) { throw "$($Entry.Role) se cerro durante el arranque." }
        if ((Get-P2PHttpStatus $Url -Backend:$Backend) -eq 200) {
            if (Get-P2PProcess $Entry) { return }
            throw "$($Entry.Role) se cerro durante el arranque."
        }
        Start-Sleep -Milliseconds 400
    } while ([DateTime]::UtcNow -lt $deadline)
    throw "$($Entry.Role) no respondio por HTTP en el tiempo esperado."
}

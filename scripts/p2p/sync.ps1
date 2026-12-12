# Sincroniza solamente la rama actual con su upstream mediante avance rapido.
[CmdletBinding()]
param()

. (Join-Path $PSScriptRoot 'comun.ps1')

Invoke-P2PLocked {
    $git = (Get-Command git.exe).Source
    Push-Location $P2PRoot
    try {
        $branch = & $git symbolic-ref --quiet --short HEAD
        if ($LASTEXITCODE -ne 0) { throw 'Selecciona una rama local antes de sincronizar.' }
        $changes = & $git --no-optional-locks status --porcelain=v1 --untracked-files=all --ignore-submodules=none
        if ($LASTEXITCODE -ne 0) { throw 'No se pudo consultar el estado del repositorio.' }
        if ($changes) { throw 'Hay cambios locales, preparados o sin seguimiento. Resuelvelos antes de sincronizar.' }

        $remote = & $git config --get "branch.$branch.remote"
        if ($LASTEXITCODE -ne 0 -or -not $remote -or $remote -eq '.') {
            throw "La rama $branch no tiene un remoto de seguimiento configurado."
        }
        $remoteRef = @(& $git config --get-all "branch.$branch.merge")
        if ($LASTEXITCODE -ne 0 -or $remoteRef.Count -ne 1 -or $remoteRef[0] -notlike 'refs/heads/*') {
            throw "Configura una sola rama remota de seguimiento para $branch."
        }
        & $git fetch --no-tags --no-recurse-submodules -- $remote $remoteRef[0] *> $null
        if ($LASTEXITCODE -ne 0) { throw 'Git no pudo traer la rama de seguimiento. Revisa su existencia, el acceso y la red.' }

        $upstream = & $git rev-parse --verify '@{upstream}^{commit}' 2>$null
        if ($LASTEXITCODE -ne 0) { throw "No se pudo resolver la rama remota de seguimiento de $branch." }
        $local = & $git rev-parse HEAD
        if ($LASTEXITCODE -ne 0) { throw 'No se pudo resolver el commit local.' }
        if ($local -eq $upstream) {
            Write-Host "La rama $branch ya esta sincronizada."
            return
        }
        & $git merge-base --is-ancestor $local $upstream
        if ($LASTEXITCODE -ne 0) {
            throw "La rama $branch tiene commits locales que el remoto no incluye. Se requiere una revision manual."
        }

        $changes = & $git --no-optional-locks status --porcelain=v1 --untracked-files=all --ignore-submodules=none
        if ($LASTEXITCODE -ne 0 -or $changes) { throw 'El directorio de trabajo cambio durante la consulta.' }
        if (@(Read-P2PProcesses | Where-Object { Get-P2PProcess $_ }).Count) {
            throw 'Deten los servicios administrados por este clon antes de actualizar sus archivos.'
        }
        $current = & $git symbolic-ref --quiet --short HEAD
        if ($LASTEXITCODE -ne 0 -or $current -ne $branch -or (& $git rev-parse HEAD) -ne $local) {
            throw 'La rama o el commit local cambio durante la consulta.'
        }
        & $git merge --ff-only --no-autostash --no-overwrite-ignore $upstream *> $null
        if ($LASTEXITCODE -ne 0) {
            throw 'Git rechazo el avance rapido. Revisa si hay divergencias o archivos ignorados que colisionen.'
        }
        Write-Host "Rama $branch actualizada mediante fast-forward. Revisa si cambiaron los manifiestos de dependencias."
    } finally {
        Pop-Location
    }
}

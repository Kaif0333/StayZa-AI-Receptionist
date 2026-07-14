$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$RepositoryRoot = Split-Path -Parent $PSScriptRoot
$LocalUv = Join-Path $RepositoryRoot ".tools\uv\uv.exe"
if (Test-Path -LiteralPath $LocalUv) {
    $UvExecutable = $LocalUv
}
else {
    $UvCommand = Get-Command uv -ErrorAction SilentlyContinue
    if ($null -eq $UvCommand) {
        throw "uv is required; run .codex/setup.ps1 first."
    }
    $UvExecutable = $UvCommand.Source
}

& $UvExecutable run python (Join-Path $PSScriptRoot "refresh_documentation_manifest.py") @args
exit $LASTEXITCODE

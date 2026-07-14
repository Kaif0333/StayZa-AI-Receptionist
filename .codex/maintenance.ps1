$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$RepositoryRoot = Split-Path -Parent $PSScriptRoot
$ToolsRoot = Join-Path $RepositoryRoot ".tools"
$NodeExecutable = Get-ChildItem -LiteralPath (Join-Path $ToolsRoot "node") -Filter node.exe -Recurse -ErrorAction SilentlyContinue |
    Where-Object { $_.FullName -match 'node-v24\.18\.0-win-(x64|arm64)\\node\.exe$' } |
    Select-Object -First 1
if ($null -eq $NodeExecutable) {
    throw "Pinned Node is missing. Run pwsh -File .codex/setup.ps1 first."
}

$NodeHome = Split-Path -Parent $NodeExecutable.FullName
$ToolsBin = Join-Path $ToolsRoot "bin"
$UvHome = Join-Path $ToolsRoot "uv"
$PnpmExecutable = Join-Path $ToolsBin "pnpm.cmd"
if (-not (Test-Path -LiteralPath $PnpmExecutable)) {
    throw "Pinned pnpm is missing. Run pwsh -File .codex/setup.ps1 first."
}
$env:PATH = "$NodeHome;$ToolsBin;$UvHome;$env:PATH"

Push-Location $RepositoryRoot
try {
    function Invoke-PnpmCommand {
        param([string[]] $PnpmArguments)
        & $PnpmExecutable @PnpmArguments
        if ($LASTEXITCODE -ne 0) {
            throw "pnpm $($PnpmArguments -join ' ') failed with status $LASTEXITCODE"
        }
    }

    Invoke-PnpmCommand @("install", "--frozen-lockfile")
    & (Join-Path $UvHome "uv.exe") sync --frozen --all-groups
    if ($LASTEXITCODE -ne 0) {
        throw "uv sync failed with status $LASTEXITCODE"
    }
    Invoke-PnpmCommand @("migrate")
    Invoke-PnpmCommand @("lint")
    Invoke-PnpmCommand @("typecheck")
    Invoke-PnpmCommand @("test")
    Invoke-PnpmCommand @("build")
}
finally {
    Pop-Location
}

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$UvVersion = "0.11.28"
$InstallerUrl = "https://astral.sh/uv/0.11.28/install.ps1"
$ExpectedSha256 = "09ac738e5c5eea1d94284b80ceb49b81097891218a79751d08116cd8552b492d"
$RepositoryRoot = Split-Path -Parent $PSScriptRoot
$InstallDirectory = Join-Path $RepositoryRoot ".tools\uv"
$TemporaryInstaller = Join-Path ([IO.Path]::GetTempPath()) ("stayza-uv-" + [guid]::NewGuid().ToString("N") + ".ps1")

try {
    Invoke-WebRequest -Uri $InstallerUrl -OutFile $TemporaryInstaller -UseBasicParsing
    $ActualSha256 = (Get-FileHash -LiteralPath $TemporaryInstaller -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($ActualSha256 -ne $ExpectedSha256) {
        throw "uv installer checksum mismatch: expected $ExpectedSha256 but received $ActualSha256"
    }

    New-Item -ItemType Directory -Force -Path $InstallDirectory | Out-Null
    $env:UV_INSTALL_DIR = $InstallDirectory
    $env:UV_NO_MODIFY_PATH = "1"
    $PowerShellExecutable = (Get-Process -Id $PID).Path
    & $PowerShellExecutable -NoProfile -ExecutionPolicy Bypass -File $TemporaryInstaller
    if ($LASTEXITCODE -ne 0) {
        throw "The verified uv installer exited with status $LASTEXITCODE"
    }
}
finally {
    if (Test-Path -LiteralPath $TemporaryInstaller) {
        Remove-Item -LiteralPath $TemporaryInstaller -Force
    }
}

$UvExecutable = Join-Path $InstallDirectory "uv.exe"
if (-not (Test-Path -LiteralPath $UvExecutable)) {
    throw "uv was not installed at the expected repository-local path: $UvExecutable"
}
$InstalledVersion = (& $UvExecutable --version).Trim()
if ($InstalledVersion -notmatch "^uv $([regex]::Escape($UvVersion))(?:\s|$)") {
    throw "uv $UvVersion is required; found $InstalledVersion"
}

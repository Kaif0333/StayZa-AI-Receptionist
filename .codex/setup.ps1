$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$NodeVersion = "24.18.0"
$PnpmVersion = "11.13.0"
$UvVersion = "0.11.28"
$RepositoryRoot = Split-Path -Parent $PSScriptRoot
$ToolsRoot = Join-Path $RepositoryRoot ".tools"
$ToolsBin = Join-Path $ToolsRoot "bin"
$NodeRoot = Join-Path $ToolsRoot "node"

$Architecture = [System.Runtime.InteropServices.RuntimeInformation]::OSArchitecture.ToString()
switch ($Architecture) {
    "X64" {
        $NodeArchiveName = "node-v$NodeVersion-win-x64.zip"
        $NodeArchiveSha256 = "0ae68406b42d7725661da979b1403ec9926da205c6770827f33aac9d8f26e821"
    }
    "Arm64" {
        $NodeArchiveName = "node-v$NodeVersion-win-arm64.zip"
        $NodeArchiveSha256 = "f274669adb93b1fd0fbf8f21fd078609e9dcc84333d4f2718d2dde3f9a161a01"
    }
    default {
        throw "StayZa setup supports Windows x64 and Arm64; detected $Architecture"
    }
}

$NodeDirectoryName = [IO.Path]::GetFileNameWithoutExtension($NodeArchiveName)
$NodeHome = Join-Path $NodeRoot $NodeDirectoryName
$NodeExecutable = Join-Path $NodeHome "node.exe"

if (-not (Test-Path -LiteralPath $NodeExecutable)) {
    $NodeArchiveUrl = "https://nodejs.org/dist/v$NodeVersion/$NodeArchiveName"
    $TemporaryArchive = Join-Path ([IO.Path]::GetTempPath()) ("stayza-node-" + [guid]::NewGuid().ToString("N") + ".zip")
    $TemporaryExtract = Join-Path ([IO.Path]::GetTempPath()) ("stayza-node-" + [guid]::NewGuid().ToString("N"))
    try {
        Invoke-WebRequest -Uri $NodeArchiveUrl -OutFile $TemporaryArchive -UseBasicParsing
        $ActualSha256 = (Get-FileHash -LiteralPath $TemporaryArchive -Algorithm SHA256).Hash.ToLowerInvariant()
        if ($ActualSha256 -ne $NodeArchiveSha256) {
            throw "Node archive checksum mismatch: expected $NodeArchiveSha256 but received $ActualSha256"
        }

        New-Item -ItemType Directory -Force -Path $NodeRoot, $TemporaryExtract | Out-Null
        Expand-Archive -LiteralPath $TemporaryArchive -DestinationPath $TemporaryExtract
        if (Test-Path -LiteralPath $NodeHome) {
            $ResolvedNodeHome = (Resolve-Path -LiteralPath $NodeHome).Path
            $ResolvedNodeRoot = (Resolve-Path -LiteralPath $NodeRoot).Path
            if (-not $ResolvedNodeHome.StartsWith($ResolvedNodeRoot, [System.StringComparison]::OrdinalIgnoreCase)) {
                throw "Refusing to replace a Node path outside $ResolvedNodeRoot"
            }
            Remove-Item -LiteralPath $ResolvedNodeHome -Recurse -Force
        }
        Move-Item -LiteralPath (Join-Path $TemporaryExtract $NodeDirectoryName) -Destination $NodeHome
    }
    finally {
        if (Test-Path -LiteralPath $TemporaryArchive) {
            Remove-Item -LiteralPath $TemporaryArchive -Force
        }
        if (Test-Path -LiteralPath $TemporaryExtract) {
            Remove-Item -LiteralPath $TemporaryExtract -Recurse -Force
        }
    }
}

$InstalledNodeVersion = (& $NodeExecutable --version).Trim().TrimStart("v")
if ($InstalledNodeVersion -ne $NodeVersion) {
    throw "Node $NodeVersion is required; found $InstalledNodeVersion"
}

$UvExecutable = Join-Path $ToolsRoot "uv\uv.exe"
$InstalledUvVersion = if (Test-Path -LiteralPath $UvExecutable) { (& $UvExecutable --version).Trim() } else { "" }
if ($InstalledUvVersion -notmatch "^uv $([regex]::Escape($UvVersion))(?:\s|$)") {
    & (Join-Path $RepositoryRoot "scripts\bootstrap-uv.ps1")
}

New-Item -ItemType Directory -Force -Path $ToolsBin | Out-Null
$env:PATH = "$NodeHome;$ToolsBin;$(Join-Path $ToolsRoot 'uv');$env:PATH"
$CorepackExecutable = Join-Path $NodeHome "corepack.cmd"
if (-not (Test-Path -LiteralPath $CorepackExecutable)) {
    throw "The pinned Node distribution does not contain Corepack at $CorepackExecutable"
}

& $CorepackExecutable enable --install-directory $ToolsBin
if ($LASTEXITCODE -ne 0) {
    throw "Corepack enable failed with status $LASTEXITCODE"
}
& $CorepackExecutable prepare "pnpm@$PnpmVersion" --activate
if ($LASTEXITCODE -ne 0) {
    throw "Corepack pnpm activation failed with status $LASTEXITCODE"
}

$PnpmExecutable = Join-Path $ToolsBin "pnpm.cmd"
$InstalledPnpmVersion = (& $PnpmExecutable --version).Trim()
if ($InstalledPnpmVersion -ne $PnpmVersion) {
    throw "pnpm $PnpmVersion is required; found $InstalledPnpmVersion"
}

Push-Location $RepositoryRoot
try {
    & $PnpmExecutable bootstrap
    if ($LASTEXITCODE -ne 0) {
        throw "StayZa bootstrap failed with status $LASTEXITCODE"
    }
}
finally {
    Pop-Location
}

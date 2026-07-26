$ErrorActionPreference = "Stop"

$repositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$artifactsDirectory = Join-Path $repositoryRoot "artifacts"
$javascriptSbom = Join-Path $artifactsDirectory "sbom-javascript.json"
$pythonSbom = Join-Path $artifactsDirectory "sbom-python.json"
$stagingDirectory = Join-Path ([IO.Path]::GetTempPath()) "stayza-sbom-$PID"
$cycloneDxLog = Join-Path $stagingDirectory ".cyclonedx-npm.log"

function Assert-Sbom {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path,
        [Parameter(Mandatory = $true)]
        [string]$Label
    )

    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) {
        throw "$Label SBOM was not created: $Path"
    }
    $file = Get-Item -LiteralPath $Path
    if ($file.Length -le 0) {
        throw "$Label SBOM is empty: $Path"
    }
    $document = Get-Content -LiteralPath $Path -Raw | ConvertFrom-Json
    if ($null -eq $document.components -or $document.components.Count -le 0) {
        throw "$Label SBOM contains no components: $Path"
    }
    Write-Host "$Label SBOM: $($document.components.Count) components"
}

function Copy-Manifest {
    param([Parameter(Mandatory = $true)][string]$RelativePath)

    $destination = Join-Path $stagingDirectory $RelativePath
    New-Item -ItemType Directory -Path (Split-Path -Parent $destination) -Force | Out-Null
    Copy-Item -LiteralPath (Join-Path $repositoryRoot $RelativePath) -Destination $destination
}

function Remove-StagingDirectory {
    $tempRoot = [IO.Path]::GetFullPath([IO.Path]::GetTempPath())
    $target = [IO.Path]::GetFullPath($stagingDirectory)
    if (-not $target.StartsWith($tempRoot, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Refusing to remove non-temporary SBOM staging directory: $target"
    }
    $longPath = "\\?\$target"
    for ($attempt = 1; $attempt -le 5; $attempt++) {
        if (-not [IO.Directory]::Exists($longPath)) {
            return
        }
        try {
            [IO.Directory]::Delete($longPath, $true)
        }
        catch {
            if ($attempt -eq 5) {
                throw
            }
            Start-Sleep -Milliseconds 200
        }
    }
}

New-Item -ItemType Directory -Path $artifactsDirectory -Force | Out-Null
New-Item -ItemType Directory -Path $stagingDirectory -Force | Out-Null
Copy-Manifest "package.json"
Copy-Manifest "pnpm-lock.yaml"
Copy-Manifest "pnpm-workspace.yaml"
foreach ($manifest in Get-ChildItem -LiteralPath (Join-Path $repositoryRoot "apps"), (Join-Path $repositoryRoot "packages") -Filter "package.json" -Depth 1) {
    Copy-Manifest $manifest.FullName.Substring($repositoryRoot.Length + 1)
}
$patchesDirectory = Join-Path $repositoryRoot "patches"
if (Test-Path -LiteralPath $patchesDirectory -PathType Container) {
    foreach ($patch in Get-ChildItem -LiteralPath $patchesDirectory -Filter "*.patch" -File) {
        Copy-Manifest $patch.FullName.Substring($repositoryRoot.Length + 1)
    }
}

try {
    # cyclonedx-npm is npm-specific. A temporary hoisted install, resolved from
    # the committed pnpm lockfile, avoids traversing pnpm's isolated symlink graph.
    & pnpm --dir $stagingDirectory install --frozen-lockfile --ignore-scripts --config.node-linker=hoisted
    if ($LASTEXITCODE -ne 0) {
        throw "SBOM staging install failed"
    }
    & npm --prefix $stagingDirectory shrinkwrap --ignore-scripts
    if ($LASTEXITCODE -ne 0) {
        throw "SBOM staging lockfile conversion failed"
    }
    Push-Location $stagingDirectory
    try {
        New-Item -ItemType Directory -Path "artifacts" -Force | Out-Null
        & node (Join-Path $repositoryRoot "scripts/security/run-cyclonedx-npm.mjs") --output-file artifacts/sbom-javascript.json --output-format JSON --package-lock-only --ignore-npm-errors --output-reproducible
        if ($LASTEXITCODE -ne 0) {
            throw "JavaScript SBOM generation failed"
        }
    }
    finally {
        Pop-Location
    }
    Move-Item -LiteralPath (Join-Path $stagingDirectory "artifacts\sbom-javascript.json") -Destination $javascriptSbom -Force
    Remove-Item -LiteralPath $cycloneDxLog -Force -ErrorAction SilentlyContinue

    Push-Location $repositoryRoot
    try {
        & uv run cyclonedx-py environment --output-file artifacts/sbom-python.json --output-format JSON
        if ($LASTEXITCODE -ne 0) {
            throw "Python SBOM generation failed"
        }
    }
    finally {
        Pop-Location
    }

    Assert-Sbom -Path $javascriptSbom -Label "JavaScript"
    Assert-Sbom -Path $pythonSbom -Label "Python"
}
finally {
    Remove-StagingDirectory
}

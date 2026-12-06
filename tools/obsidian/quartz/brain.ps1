<#
.SYNOPSIS
  Builds the Second Brain of ModernMath with Quartz and previews it in the browser.

.DESCRIPTION
  Generates the Obsidian vault of the whole encyclopaedia from this repository
  (tools/obsidian/make_vaults.py), copies it into the content folder of the Quartz
  installation that setup-quartz.ps1 made, and runs Quartz: by default its preview
  server at http://localhost:8080, which rebuilds when files change; with -Build only
  the static site, in the folder public of the Quartz installation.

  setup-quartz.ps1 installs the command modernmath-brain, which runs this script.

.EXAMPLE
  modernmath-brain              # build and preview at http://localhost:8080
  modernmath-brain -Port 8090   # another port
  modernmath-brain -Build       # build the static site only
#>
param(
  [string]$Quartz = "$HOME\Quartz",
  [int]$Port = 8080,
  [switch]$Build
)

$Repo = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..")).Path
$Vault = Join-Path $env:TEMP "modernmath-brain-vault"
$env:PYTHONUTF8 = "1"   # the repository's tools read their UTF-8 files without naming the encoding

if (-not (Test-Path (Join-Path $Quartz "quartz.config.yaml"))) {
  Write-Host "No Quartz installation at ${Quartz}: run tools\obsidian\quartz\setup-quartz.ps1 first." -ForegroundColor Red
  exit 1
}

Write-Host "Generating the vault from $Repo ..."
python (Join-Path $Repo "tools\obsidian\make_vaults.py") $Vault --split none
if ($LASTEXITCODE -ne 0) { Write-Host "make_vaults.py failed." -ForegroundColor Red; exit 1 }

$Content = Join-Path $Quartz "content"
if (Test-Path $Content) { Remove-Item $Content -Recurse -Force }
Copy-Item (Join-Path $Vault "ModernMath") $Content -Recurse

Push-Location $Quartz
try {
  if ($Build) {
    npx quartz build
    Write-Host "Site written to $(Join-Path $Quartz 'public')"
  } else {
    Write-Host "Building; the Second Brain opens at http://localhost:$Port when the build is done (about a minute). Ctrl+C stops the server."
    npx quartz build --serve --port $Port
  }
} finally {
  Pop-Location
}

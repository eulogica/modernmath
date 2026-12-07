<#
.SYNOPSIS
  Installs Quartz on this PC for the Second Brain of ModernMath, and the command
  modernmath-brain.

.DESCRIPTION
  1. Checks for Node.js 22.22 or later, which Quartz needs, and installs the current
     LTS release with winget if it is missing or older.
  2. Clones Quartz into $HOME\Quartz (or -Quartz), at the commit this configuration was
     tested with, installs its packages and copies in the ModernMath configuration
     (quartz.config.yaml and custom.scss, next to this script).
  3. Writes modernmath-brain.cmd into $HOME\bin and adds that folder to your PATH, so that
     the command modernmath-brain works in any new PowerShell or Command Prompt window.

  Run it again to update Quartz's configuration after a git pull of this repository.

.EXAMPLE
  powershell -ExecutionPolicy Bypass -File tools\obsidian\quartz\setup-quartz.ps1
#>
param(
  [string]$Quartz = "$HOME\Quartz",
  [string]$Commit = "92c48e9"   # Quartz 5.5.0 and later fixes, 5 December 2026
)

function Fail($msg) { Write-Host $msg -ForegroundColor Red; exit 1 }
function NodeVersion {
  try { return [version]((node --version) -replace '^v', '') } catch { return $null }
}

$Here = $PSScriptRoot
$Need = [version]"22.22.0"

# 1. Node.js
$v = NodeVersion
if (-not $v -or $v -lt $Need) {
  Write-Host "Node.js $Need or later is needed (found: $v). Installing Node.js LTS with winget ..."
  winget install --id OpenJS.NodeJS.LTS -e --accept-source-agreements --accept-package-agreements
  $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User")
  $v = NodeVersion
  if (-not $v -or $v -lt $Need) {
    Fail "Node.js is still missing or older than $Need. Install the LTS release from https://nodejs.org, open a new PowerShell window and run this script again."
  }
}
Write-Host "Node.js $v"

# 2. Quartz
if (-not (Test-Path (Join-Path $Quartz ".git"))) {
  Write-Host "Cloning Quartz into $Quartz ..."
  git clone https://github.com/jackyzha0/quartz.git $Quartz
  if ($LASTEXITCODE -ne 0) { Fail "git clone failed." }
}
git -C $Quartz fetch --quiet origin
git -C $Quartz checkout --quiet $Commit
if ($LASTEXITCODE -ne 0) { Fail "Could not check out Quartz $Commit in $Quartz." }

Push-Location $Quartz
try {
  npm ci --no-audit --no-fund
  if ($LASTEXITCODE -ne 0) { Fail "npm ci failed." }
  Copy-Item (Join-Path $Here "quartz.config.yaml") (Join-Path $Quartz "quartz.config.yaml") -Force
  Copy-Item (Join-Path $Here "custom.scss") (Join-Path $Quartz "quartz\styles\custom.scss") -Force
  npx quartz plugin install --from-config
  if ($LASTEXITCODE -ne 0) { Fail "Installing the Quartz plugins failed." }
} finally {
  Pop-Location
}

# 3. The command modernmath-brain
$Bin = Join-Path $HOME "bin"
New-Item -ItemType Directory -Force $Bin | Out-Null
$Brain = Join-Path $Here "brain.ps1"
$Cmd = "@echo off`r`npowershell -NoProfile -ExecutionPolicy Bypass -File `"$Brain`" -Quartz `"$Quartz`" %*`r`n"
[IO.File]::WriteAllText((Join-Path $Bin "modernmath-brain.cmd"), $Cmd, (New-Object Text.ASCIIEncoding))

$UserPath = [Environment]::GetEnvironmentVariable("Path", "User")
if (-not $UserPath) { $UserPath = "" }
if (-not (($UserPath -split ';') -contains $Bin)) {
  [Environment]::SetEnvironmentVariable("Path", ($UserPath.TrimEnd(';') + ";" + $Bin).TrimStart(';'), "User")
  Write-Host "Added $Bin to your PATH."
}
$env:Path = $env:Path + ";" + $Bin

Write-Host ""
Write-Host "Quartz is installed in $Quartz." -ForegroundColor Green
Write-Host "Run  modernmath-brain  (in this or any new window) to build the Second Brain and preview it at http://localhost:8080."

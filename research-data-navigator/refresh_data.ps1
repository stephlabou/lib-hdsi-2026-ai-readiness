# Downloads the shared Google Drive folder into data/ with a date-stamped subfolder.
# Usage: powershell -File refresh_data.ps1
# Requires: Python 3 and pip (installs gdown automatically if missing).

$ErrorActionPreference = "Stop"
$skillDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$dataDir = Join-Path $skillDir "data"
$driveFolderUrl = "https://drive.google.com/drive/folders/1J1twiIPc3HPAPSfEEbOSwz3_T31MED2_"
$dateStamp = Get-Date -Format "yyyyMMdd"
$destName = "Library Content Sources-$dateStamp"
$destPath = Join-Path $dataDir $destName

# Ensure data directory exists
if (-not (Test-Path $dataDir)) { New-Item -ItemType Directory -Path $dataDir -Force | Out-Null }

# Ensure gdown is installed
$gdownInstalled = & python -c "import gdown; print('yes')" 2>$null
if ($gdownInstalled -ne "yes") {
    Write-Host "Installing gdown..."
    & pip install gdown --quiet
}

# Download the folder
Write-Host "Downloading $driveFolderUrl ..."
& python -m gdown --folder $driveFolderUrl -O $destPath --remaining-ok

if ($LASTEXITCODE -ne 0) {
    Write-Error "gdown failed with exit code $LASTEXITCODE"
    exit 1
}

# gdown may nest a folder named "Library Content Sources" inside $destPath; flatten if so
$inner = Join-Path $destPath "Library Content Sources"
if (Test-Path $inner) {
    $parent = Split-Path -Parent $destPath
    Get-ChildItem $inner | Move-Item -Destination $destPath -Force
    Remove-Item $inner -Recurse -Force
}

# Remove any zip archives in the data directory (downloaded or pre-existing)
Get-ChildItem $dataDir -Filter "*.zip" | ForEach-Object {
    Write-Host "Removing zip: $($_.Name)"
    Remove-Item $_.FullName -Force
}

# Report inventory
Write-Host "`nDownloaded to: $destPath"
Get-ChildItem $destPath -Recurse -File | ForEach-Object {
    $rel = $_.FullName.Replace($destPath, "").TrimStart("\")
    Write-Host "  $rel [$($_.Length) bytes]"
}
Write-Host "`nDone."


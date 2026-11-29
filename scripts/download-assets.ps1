# Downloads every image listed in assets/asset-manifest.csv from the current
# bzchemical.com site into the right folder of this repository.
# Usage (PowerShell, from the repository root):
#   powershell -ExecutionPolicy Bypass -File scripts\download-assets.ps1
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
Import-Csv "assets\asset-manifest.csv" | ForEach-Object {
    $row = $_
    $dest = Join-Path $root ($row.local_path -replace '/', '\')
    New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
    try {
        Invoke-WebRequest -Uri $row.source_url -OutFile $dest -UserAgent $ua -ErrorAction Stop
        Write-Host "OK      $($row.local_path)"
    } catch {
        if (Test-Path $dest) { Remove-Item $dest -Force }
        if ($row.required -eq "yes") { Write-Host "FAILED  $($row.local_path)  <- $($row.source_url)" -ForegroundColor Red }
        else { Write-Host "skipped $($row.local_path) (optional, not found)" -ForegroundColor DarkGray }
    }
}
Write-Host "Done. Required files that FAILED can be saved manually from the URL shown."

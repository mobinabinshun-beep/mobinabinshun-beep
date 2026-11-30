# N.U Game Discovery 0.1
# Read-only discovery for a user-selected game folder. Does not execute installers or modify files.
param(
  [Parameter(Mandatory=$true)][string]$Path,
  [string]$OutputPath = ""
)
$ErrorActionPreference = "Stop"
if (-not (Test-Path -LiteralPath $Path -PathType Container)) { throw "Selected folder does not exist." }
$root = (Get-Item -LiteralPath $Path).FullName
$desktop = [Environment]::GetFolderPath("Desktop")
if ([string]::IsNullOrEmpty($OutputPath)) {
  if ([string]::IsNullOrEmpty($desktop)) { $desktop = $env:TEMP }
  $OutputPath = Join-Path $desktop ("NU-Game-Discovery-" + (Get-Date -Format "yyyyMMdd-HHmmss") + ".txt")
}
$files = @(Get-ChildItem -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue | Where-Object { -not $_.PSIsContainer })
$games = @()
$installers = @()
foreach ($file in $files) {
  $name = $file.Name.ToLowerInvariant()
  if ($name -eq "gta_sa.exe") {
    $version = "نامشخص"
    try { if ($file.VersionInfo.FileVersion) { $version = $file.VersionInfo.FileVersion } } catch {}
    $games += ("GTA San Andreas executable: " + $file.FullName + " | FileVersion: " + $version + " | Size: " + $file.Length)
  }
  if ($name -eq "gta_sa.set" -or $name -eq "gta_sa.exe") {
    # Presence is evidence only; it does not establish edition, legitimacy, or mod state.
  }
  if ($name -match '^(setup|install|installer|unins[0-9]*|uninstall)\.(exe|msi)$' -or $file.Extension.ToLowerInvariant() -eq ".msi") {
    $description = ""
    $version = ""
    try { $description = $file.VersionInfo.FileDescription; $version = $file.VersionInfo.FileVersion } catch {}
    $installers += ("Possible installer (not executed): " + $file.FullName + " | Description: " + $description + " | Version: " + $version + " | Size: " + $file.Length)
  }
}
$lines = New-Object System.Collections.ArrayList
[void]$lines.Add("N.U Game Discovery 0.1")
[void]$lines.Add("Selected folder: " + $root)
[void]$lines.Add("Scan time: " + (Get-Date -Format "yyyy-MM-dd HH:mm:ss"))
[void]$lines.Add("Files inspected: " + $files.Count)
[void]$lines.Add("")
[void]$lines.Add("=== Recognized game markers ===")
if ($games.Count -eq 0) { [void]$lines.Add("No supported game executable marker found.") } else { foreach ($item in $games) { [void]$lines.Add($item) } }
[void]$lines.Add("")
[void]$lines.Add("=== Possible setup / installer files (not executed) ===")
if ($installers.Count -eq 0) { [void]$lines.Add("No likely installer filename or MSI package found in selected folder.") } else { foreach ($item in $installers) { [void]$lines.Add($item) } }
[void]$lines.Add("")
[void]$lines.Add("Safety: This report is heuristic. It does not prove authenticity, ownership, game version, integrity, or safety.")
[void]$lines.Add("No installer was launched. No game file or Windows setting was changed.")
$outDir = Split-Path -Parent $OutputPath
if (-not [string]::IsNullOrEmpty($outDir) -and -not (Test-Path -LiteralPath $outDir)) { New-Item -ItemType Directory -Path $outDir -Force | Out-Null }
$lines | Out-File -LiteralPath $OutputPath -Encoding UTF8
Write-Host ("Report saved: " + $OutputPath)

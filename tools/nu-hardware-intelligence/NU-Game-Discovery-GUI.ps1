# N.U Game Discovery UI 0.1 - read-only folder picker
$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.Windows.Forms
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$scanner = Join-Path $base "NU-Game-Discovery.ps1"
if (-not (Test-Path -LiteralPath $scanner)) { [System.Windows.Forms.MessageBox]::Show("Game discovery module is missing. Reinstall N.U.","N.U") | Out-Null; exit 1 }
$dialog = New-Object System.Windows.Forms.FolderBrowserDialog
$dialog.Description = "Choose the game folder or the folder that contains its setup files. N.U will only read file names and metadata."
$dialog.ShowNewFolderButton = $false
if ($dialog.ShowDialog() -ne [System.Windows.Forms.DialogResult]::OK) { exit 0 }
$desktop = [Environment]::GetFolderPath("Desktop")
if ([string]::IsNullOrEmpty($desktop)) { $desktop = $env:TEMP }
$report = Join-Path $desktop ("NU-Game-Discovery-" + (Get-Date -Format "yyyyMMdd-HHmmss") + ".txt")
try {
  & $scanner -Path $dialog.SelectedPath -OutputPath $report
  if ($LASTEXITCODE -ne 0 -and -not (Test-Path -LiteralPath $report)) { throw "The scan did not produce a report." }
  Start-Process -FilePath "notepad.exe" -ArgumentList ('"' + $report + '"')
} catch {
  [System.Windows.Forms.MessageBox]::Show($_.Exception.Message,"N.U - Game Discovery") | Out-Null
  exit 1
}

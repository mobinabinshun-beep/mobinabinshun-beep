$ErrorActionPreference = "Stop"
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$launcher = Join-Path $base "NU-Portable.cmd"
if (-not (Test-Path $launcher)) { throw "NU-Portable.cmd not found. Keep package files together." }
$desktop = [Environment]::GetFolderPath("Desktop")
$shortcutPath = Join-Path $desktop "N.U Hardware Intelligence.lnk"
$wsh = New-Object -ComObject WScript.Shell
$link = $wsh.CreateShortcut($shortcutPath)
$link.TargetPath = $env:ComSpec
$link.Arguments = '/c ""' + $launcher + '""'
$link.WorkingDirectory = $base
$link.Description = "N.U - Offline hardware information"
$link.Save()
Write-Host "Shortcut created on Desktop. Keep the program folder in its current location."

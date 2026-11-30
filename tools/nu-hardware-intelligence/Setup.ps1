$ErrorActionPreference = "Stop"
$source = Split-Path -Parent $MyInvocation.MyCommand.Path
if ([string]::IsNullOrEmpty($env:LOCALAPPDATA)) { throw "Local application data folder is unavailable." }
$target = Join-Path $env:LOCALAPPDATA "Programs\NU-Hardware-Intelligence"
$required = @("NU-Portable.cmd","NU-Hardware-Intelligence-GUI.ps1","NU-Hardware-Inventory.ps1","NU-Game-Discovery.ps1","NU-Game-Discovery-GUI.ps1","NU-Game-Discovery.cmd")
foreach ($name in $required) {
  if (-not (Test-Path (Join-Path $source $name))) { throw ("Required package file is missing: " + $name) }
}
if (-not (Test-Path $target)) { New-Item -ItemType Directory -Path $target -Force | Out-Null }
foreach ($name in $required) { Copy-Item -LiteralPath (Join-Path $source $name) -Destination (Join-Path $target $name) -Force }
$docs = @("QUICK-START-fa.md","GAME-DISCOVERY-GUIDE-fa.md","README-fa.md","LANGUAGE-ARCHITECTURE.md")
foreach ($doc in $docs) { $docPath = Join-Path $source $doc; if (Test-Path $docPath) { Copy-Item -LiteralPath $docPath -Destination (Join-Path $target $doc) -Force } }
$desktop = [Environment]::GetFolderPath("Desktop")
$shortcutPath = Join-Path $desktop "N.U Hardware Intelligence.lnk"
$ps = Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0\powershell.exe"
$wsh = New-Object -ComObject WScript.Shell
$link = $wsh.CreateShortcut($shortcutPath)
$link.TargetPath = $ps
$link.Arguments = '-NoProfile -ExecutionPolicy Bypass -STA -File "' + (Join-Path $target "NU-Hardware-Intelligence-GUI.ps1") + '"'
$link.WorkingDirectory = $target
$link.Description = "N.U offline hardware inventory (read-only)"
$link.Save()
$gameLinkPath = Join-Path $desktop "N.U - Find a Game.lnk"
$gameLink = $wsh.CreateShortcut($gameLinkPath)
$gameLink.TargetPath = $ps
$gameLink.Arguments = '-NoProfile -ExecutionPolicy Bypass -STA -File "' + (Join-Path $target "NU-Game-Discovery-GUI.ps1") + '"'
$gameLink.WorkingDirectory = $target
$gameLink.Description = "N.U read-only game and setup-file discovery"
$gameLink.Save()
Write-Host "N.U installed for the current Windows user."
Write-Host ("Program folder: " + $target)
Write-Host ("Desktop shortcut: " + $shortcutPath)
Write-Host ("Game discovery shortcut: " + $gameLinkPath)
Write-Host "No administrator permission, internet connection, or third-party application is required."
Write-Host "Windows PowerShell and .NET Framework are Windows components used by the interface."

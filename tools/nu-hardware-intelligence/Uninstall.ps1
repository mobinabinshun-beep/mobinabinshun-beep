$desktop = [Environment]::GetFolderPath("Desktop")
$shortcut = Join-Path $desktop "N.U Hardware Intelligence.lnk"
$gameShortcut = Join-Path $desktop "N.U - Find a Game.lnk"
if (Test-Path $shortcut) { Remove-Item -LiteralPath $shortcut -Force }
if (Test-Path $gameShortcut) { Remove-Item -LiteralPath $gameShortcut -Force }
$target = Join-Path $env:LOCALAPPDATA "Programs\NU-Hardware-Intelligence"
if (Test-Path $target) { Remove-Item -LiteralPath $target -Recurse -Force }
Write-Host "N.U application files and its Desktop shortcut were removed."
Write-Host "Reports saved separately on the Desktop were not deleted."

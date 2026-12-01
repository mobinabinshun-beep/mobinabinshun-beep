$desktop = [Environment]::GetFolderPath("Desktop")
$linkPath = Join-Path $desktop "N.U Studio.lnk"
$target = Join-Path $env:LOCALAPPDATA "Programs\NU-Studio"
if (Test-Path -LiteralPath $linkPath) {
 $wsh = New-Object -ComObject WScript.Shell
 $existingLink = $wsh.CreateShortcut($linkPath)
 $expectedTarget = Join-Path $target "NU-Studio.cmd"
 if ($existingLink.TargetPath -eq $expectedTarget) { Remove-Item -LiteralPath $linkPath -Force }
}
$files = @("N.U-Studio.ico","NU-Studio.ps1","NU-Studio.cmd","NU-Tiny-World.ps1","NU-Pixel-Workshop.ps1","Uninstall.ps1","Uninstall.cmd","USER-GUIDE-fa.md","START-HERE.txt","product.json")
foreach ($item in $files) { $p=Join-Path $target $item; if (Test-Path -LiteralPath $p) { Remove-Item -LiteralPath $p -Force } }
$moduleFiles = @("NU-LanguageContext.ps1","NU-Hardware-Intelligence-GUI.ps1","NU-Hardware-Inventory.ps1","NU-Game-Discovery-GUI.ps1","NU-Game-Discovery.ps1")
foreach ($item in $moduleFiles) { $p=Join-Path $target ("modules\" + $item); if (Test-Path -LiteralPath $p) { Remove-Item -LiteralPath $p -Force } }
$moduleDir=Join-Path $target "modules"
if (Test-Path -LiteralPath $moduleDir) { if (@(Get-ChildItem -LiteralPath $moduleDir).Count -eq 0) { Remove-Item -LiteralPath $moduleDir -Force } }
if (Test-Path -LiteralPath $target) { if (@(Get-ChildItem -LiteralPath $target).Count -eq 0) { Remove-Item -LiteralPath $target -Force } }
Write-Host "N.U Studio application files and shortcut were removed."
Write-Host "Unrelated files and user projects were preserved."

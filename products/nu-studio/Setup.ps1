$ErrorActionPreference = "Stop"
$source = Split-Path -Parent $MyInvocation.MyCommand.Path
$required = @("NU-Studio.ps1","NU-Studio.cmd","modules\NU-Hardware-Intelligence-GUI.ps1","modules\NU-Hardware-Inventory.ps1","modules\NU-Game-Discovery-GUI.ps1","modules\NU-Game-Discovery.ps1","prototypes\tiny-world-lab.html")
foreach ($item in $required) { if (-not (Test-Path -LiteralPath (Join-Path $source $item))) { throw ("Package is incomplete. Missing: " + $item) } }
if ([string]::IsNullOrEmpty($env:LOCALAPPDATA)) { throw "LocalAppData is not available." }
$target = Join-Path $env:LOCALAPPDATA "Programs\NU-Studio"
if (Test-Path -LiteralPath $target) { Remove-Item -LiteralPath $target -Recurse -Force }
New-Item -ItemType Directory -Path $target -Force | Out-Null
Copy-Item -Path (Join-Path $source "*") -Destination $target -Recurse -Force
$desktop = [Environment]::GetFolderPath("Desktop")
$wsh = New-Object -ComObject WScript.Shell
$linkPath = Join-Path $desktop "N.U Studio.lnk"
$link = $wsh.CreateShortcut($linkPath)
$link.TargetPath = Join-Path $target "NU-Studio.cmd"
$link.WorkingDirectory = $target
$link.Description = "N.U Studio - offline creative workbench"
$link.Save()
Write-Host "N.U Studio installed for the current Windows user."
Write-Host ("Folder: " + $target)
Write-Host ("Desktop shortcut: " + $linkPath)
Write-Host "No internet, administrator permission, driver installation, or third-party engine is required."

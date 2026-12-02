$ErrorActionPreference = "Stop"
$source = Split-Path -Parent $MyInvocation.MyCommand.Path
$files = @(
 "N.U-Studio.ico","app\NU-Studio.ps1","app\NU-Studio.cmd","app\NU-Tiny-World.ps1","app\NU-Pixel-Workshop.ps1",
 "app\Uninstall.ps1","app\Uninstall.cmd",
 "app\modules\NU-LanguageContext.ps1",
 "app\modules\NU-Hardware-Intelligence-GUI.ps1",
 "app\modules\NU-Hardware-Inventory.ps1",
 "app\modules\NU-Game-Discovery-GUI.ps1",
 "app\modules\NU-Game-Discovery.ps1",
 "USER-GUIDE-fa.md","START-HERE.txt","product.json"
)
foreach ($item in $files) { if (-not (Test-Path -LiteralPath (Join-Path $source $item))) { throw ("Package is incomplete. Missing: " + $item) } }
if ([string]::IsNullOrEmpty($env:LOCALAPPDATA)) { throw "LocalAppData is not available." }
$target = Join-Path $env:LOCALAPPDATA "Programs\NU-Studio"
New-Item -ItemType Directory -Path $target -Force | Out-Null
New-Item -ItemType Directory -Path (Join-Path $target "modules") -Force | Out-Null
foreach ($item in $files) {
 $relative = $item
 if ($relative.StartsWith("app\",[System.StringComparison]::OrdinalIgnoreCase)) { $relative = $relative.Substring(4) }
 $destination = Join-Path $target $relative
 $parent = Split-Path -Parent $destination
 if (-not (Test-Path -LiteralPath $parent)) { New-Item -ItemType Directory -Path $parent -Force | Out-Null }
 Copy-Item -LiteralPath (Join-Path $source $item) -Destination $destination -Force
}
$desktop = [Environment]::GetFolderPath("Desktop")
$wsh = New-Object -ComObject WScript.Shell
$linkPath = Join-Path $desktop "N.U Studio.lnk"
$link = $wsh.CreateShortcut($linkPath)
$link.TargetPath = Join-Path $target "NU-Studio.cmd"
$link.WorkingDirectory = $target
$link.Description = "N.U Studio - offline creative workbench"
$iconPath = Join-Path $target "N.U-Studio.ico"
if (Test-Path -LiteralPath $iconPath) { $link.IconLocation = $iconPath + ",0" }
$link.Save()
Write-Host "N.U Studio installed for the current Windows user."
Write-Host ("Folder: " + $target)
Write-Host ("Desktop shortcut: " + $linkPath)
Write-Host "Existing unrelated files and user projects were not deleted."

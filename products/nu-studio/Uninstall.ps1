$desktop = [Environment]::GetFolderPath("Desktop")
$linkPath = Join-Path $desktop "N.U Studio.lnk"
if (Test-Path -LiteralPath $linkPath) { Remove-Item -LiteralPath $linkPath -Force }
$target = Join-Path $env:LOCALAPPDATA "Programs\NU-Studio"
if (Test-Path -LiteralPath $target) { Remove-Item -LiteralPath $target -Recurse -Force }
Write-Host "N.U Studio application files and shortcut were removed."
Write-Host "Your exported projects and reports outside the application folder were not deleted."

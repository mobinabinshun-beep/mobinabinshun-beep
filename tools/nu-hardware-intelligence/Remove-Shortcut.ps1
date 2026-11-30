$shortcutPath = Join-Path ([Environment]::GetFolderPath("Desktop")) "N.U Hardware Intelligence.lnk"
if (Test-Path $shortcutPath) { Remove-Item -LiteralPath $shortcutPath -Force; Write-Host "Shortcut removed. Program files and reports were not deleted." } else { Write-Host "Shortcut was not found." }

@echo off
setlocal
cd /d "%~dp0"
set "PS=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
if not exist "%PS%" set "PS=powershell.exe"
"%PS%" -NoProfile -ExecutionPolicy Bypass -STA -File "%~dp0NU-Hardware-Intelligence-GUI.ps1"
if errorlevel 1 ( echo. & echo N.U could not start. Check Windows PowerShell and program files. & pause )
endlocal

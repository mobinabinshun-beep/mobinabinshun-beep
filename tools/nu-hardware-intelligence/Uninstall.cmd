@echo off
setlocal
set "PS=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
if not exist "%PS%" exit /b 1
"%PS%" -NoProfile -ExecutionPolicy Bypass -File "%~dp0Uninstall.ps1"
pause
endlocal

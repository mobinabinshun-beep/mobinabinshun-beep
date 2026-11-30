@echo off
setlocal
set "PS=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
if not exist "%PS%" (
  echo Windows PowerShell was not found.
  pause
  exit /b 1
)
"%PS%" -NoProfile -ExecutionPolicy Bypass -STA -File "%~dp0NU-Game-Discovery-GUI.ps1"
endlocal

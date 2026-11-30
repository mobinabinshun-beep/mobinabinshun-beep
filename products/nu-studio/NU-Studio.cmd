@echo off
setlocal
cd /d "%~dp0"
set "PS=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
if not exist "%PS%" (echo Windows PowerShell was not found.&pause&exit /b 1)
"%PS%" -NoProfile -ExecutionPolicy Bypass -STA -File "%~dp0NU-Studio.ps1"
if errorlevel 1 (echo N.U Studio could not start.&pause)
endlocal

@echo off
setlocal
title N.U Studio Setup
cd /d "%~dp0"
set "PS=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
if not exist "%PS%" (echo Windows PowerShell was not found.&pause&exit /b 1)
"%PS%" -NoProfile -ExecutionPolicy Bypass -STA -File "%~dp0Setup.ps1"
if errorlevel 1 (echo Setup failed. No drivers or Windows settings were changed.&pause&exit /b 1)
echo N.U Studio is installed. Open its Desktop shortcut.
pause
endlocal

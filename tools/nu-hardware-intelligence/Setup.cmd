@echo off
setlocal
title N.U Hardware Intelligence Setup
cd /d "%~dp0"
set "PS=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
if not exist "%PS%" (
  echo Windows PowerShell was not found.
  echo This package requires the PowerShell component built into supported Windows versions.
  pause
  exit /b 1
)
"%PS%" -NoProfile -ExecutionPolicy Bypass -STA -File "%~dp0Setup.ps1"
if errorlevel 1 (
  echo.
  echo Setup failed. No system driver or Windows setting was changed.
  pause
  exit /b 1
)
echo.
echo N.U is installed. You can launch it from the Desktop shortcut.
pause
endlocal

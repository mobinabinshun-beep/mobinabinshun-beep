@echo off
setlocal
title N.U Studio Setup
cd /d "%~dp0"
set "PS=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
if not exist "%PS%" (echo Windows PowerShell was not found.&pause&exit /b 1)
set "LOGROOT=%LOCALAPPDATA%\N.U\Logs"
if "%LOCALAPPDATA%"=="" set "LOGROOT=%TEMP%\N.U-Logs"
if not exist "%LOGROOT%" mkdir "%LOGROOT%" >nul 2>&1
set "LOG=%LOGROOT%\setup.log"
echo [%date% %time%] Setup started>>"%LOG%"
"%PS%" -NoProfile -ExecutionPolicy Bypass -STA -File "%~dp0Setup.ps1" >>"%LOG%" 2>&1
set "RESULT=%ERRORLEVEL%"
if not "%RESULT%"=="0" (
  echo Setup failed. No drivers or Windows settings were changed.
  echo Diagnostic details: %LOG%
  type "%LOG%"
  pause
  exit /b %RESULT%
)
echo N.U Studio is installed. Open its Desktop shortcut.
echo Setup completed. Log: %LOG%
pause
endlocal
exit /b 0

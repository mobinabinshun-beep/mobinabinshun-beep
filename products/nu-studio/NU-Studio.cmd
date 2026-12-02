@echo off
setlocal
cd /d "%~dp0"
set "PS=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
if not exist "%PS%" (echo Windows PowerShell was not found.&pause&exit /b 1)
set "LOGROOT=%LOCALAPPDATA%\N.U\Logs"
if "%LOCALAPPDATA%"=="" set "LOGROOT=%TEMP%\N.U-Logs"
if not exist "%LOGROOT%" mkdir "%LOGROOT%" >nul 2>&1
set "LOG=%LOGROOT%\launcher-startup.log"
echo [%date% %time%] Launch requested>>"%LOG%"
"%PS%" -NoProfile -ExecutionPolicy Bypass -STA -File "%~dp0NU-Studio.ps1" >>"%LOG%" 2>&1
set "RESULT=%ERRORLEVEL%"
if not "%RESULT%"=="0" (
  echo N.U Studio could not start. Diagnostic details:
  echo %LOG%
  type "%LOG%"
  echo.
  pause
)
endlocal
exit /b %RESULT%

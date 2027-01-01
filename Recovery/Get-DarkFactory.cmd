@echo off
REM  Downloads the dark factory into %USERPROFILE%\dark-factory. It only downloads.
set "GET=%TEMP%\Get-DarkFactory.ps1"
powershell -NoProfile -ExecutionPolicy Bypass -Command "[Net.ServicePointManager]::SecurityProtocol='Tls12'; Invoke-WebRequest -UseBasicParsing https://raw.githubusercontent.com/StewartScottRogers/ohreallymedia/main/Recovery/Get-DarkFactory.ps1 -OutFile $env:GET"
if not errorlevel 1 powershell -NoProfile -ExecutionPolicy Bypass -File "%GET%"
pause

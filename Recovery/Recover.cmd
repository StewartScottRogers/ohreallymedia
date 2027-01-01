@echo off
REM  Download this one file and run it. It fetches the current recovery script and runs it.
REM  Kept free of labels and brackets, so that it works however its line endings arrive.
set "RECOVER=%TEMP%\Recover.ps1"
powershell -NoProfile -ExecutionPolicy Bypass -Command "[Net.ServicePointManager]::SecurityProtocol='Tls12'; Invoke-WebRequest -UseBasicParsing https://raw.githubusercontent.com/StewartScottRogers/ohreallymedia/main/Recovery/Recover.ps1 -OutFile $env:RECOVER"
if not errorlevel 1 powershell -NoProfile -ExecutionPolicy Bypass -File "%RECOVER%"
pause

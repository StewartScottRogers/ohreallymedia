@echo off
REM  Save everything, then stop the dark factory.
pwsh -NoProfile -ExecutionPolicy Bypass -File "%~dp0Stop-Factory.ps1" -Mode Close
pause

@echo off
REM  Lock the screen, back up, stop every session, sign out. Asks nothing.
pwsh -NoProfile -ExecutionPolicy Bypass -File "%~dp0Stop-Factory.ps1" -Mode Panic

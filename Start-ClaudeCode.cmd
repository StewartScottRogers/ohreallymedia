@echo off
REM  Pull this repository's changes first (Messages\README.md), then start this file again, because the
REM  pull may have replaced it. The brackets make cmd read all of it before the pull. It never stops the launch.
if defined MESSAGES_PULLED goto :messages_pulled
echo( %* | findstr /i "status dryrun nolaunch help" >nul && goto :messages_pulled
setlocal DisableDelayedExpansion
set "MESSAGES_PULLED=1"
where git >nul 2>nul && if exist "%~dp0Messages\messages.sh" (
    git -C "%~dp0." -c "alias.messages=!sh Messages/messages.sh" messages pull
    call "%~f0" %*
    exit /b
)
endlocal
:messages_pulled
set "MESSAGES_PULLED="
rem ===========================================================================
rem  Start-ClaudeCode.cmd
rem
rem  Runs Claude Code with Sonnet 5.5 on Anthropic's platform. Any settings in this terminal
rem  that point Claude Code at a local model server (such as LM Studio) are cleared first.
rem
rem  What it does:
rem    1. installs or updates Claude Code (official native installer, then claude update)
rem    2. makes sure this session talks to Anthropic and not to a local server
rem    3. checks that you have credentials (it never reads or shows your key)
rem    4. starts Claude Code in this repository with the Sonnet 5.5 model
rem
rem  Usage (run it from any terminal, or double-click it):
rem    Start-ClaudeCode.cmd                    update if needed, then start Claude Code on Sonnet 5.5
rem    Start-ClaudeCode.cmd status             show version, model, credentials, and overrides; start nothing
rem    Start-ClaudeCode.cmd nolaunch           install or update only
rem    Start-ClaudeCode.cmd dryrun             print what would run, execute nothing
rem    Start-ClaudeCode.cmd model NAME         use another model, for example claude-opus-5-5
rem    Start-ClaudeCode.cmd claude-version VER install a specific Claude Code version
rem    Start-ClaudeCode.cmd nopause            do not wait for a key press at the end
rem                                            (it never waits after Claude Code ran)
rem
rem  Credentials: set ANTHROPIC_API_KEY yourself (for example with setx, then open a new
rem  terminal), or sign in once with:  claude auth login
rem  No administrator rights are needed.
rem ===========================================================================
setlocal EnableExtensions EnableDelayedExpansion

set "SELF=%~nx0"
set "REPO=%~dp0"
if "%REPO:~-1%"=="\" set "REPO=%REPO:~0,-1%"
set "CLAUDE_BIN=%USERPROFILE%\.local\bin"
set "VERSION_LOG=%REPO%\results\tool-versions.log"
set "MODEL=claude-sonnet-5-5"
set "MODE=update"
set "LAUNCH=1"
set "DRYRUN="
set "NOPAUSE="
set "CLAUDE_PIN="
set "FAIL="
set "LAUNCHED="
set "HELP_EXIT=2"

:parse
if "%~1"=="" goto :parsed
if /i "%~1"=="status"   set "MODE=status"& shift& goto :parse
if /i "%~1"=="nolaunch" set "LAUNCH="& shift& goto :parse
if /i "%~1"=="dryrun"   set "DRYRUN=1"& shift& goto :parse
if /i "%~1"=="nopause"  set "NOPAUSE=1"& shift& goto :parse
if /i "%~1"=="model"          goto :parse_model
if /i "%~1"=="claude-version" goto :parse_claude
if /i "%~1"=="help" set "HELP_EXIT=0"& goto :help
if "%~1"=="/?" set "HELP_EXIT=0"& goto :help
echo Unknown option: %~1
goto :help

:parse_model
if "%~2"=="" echo model needs a model name.& goto :help
set "MODEL=%~2"
shift
shift
goto :parse

:parse_claude
if "%~2"=="" echo claude-version needs a version number.& goto :help
set "CLAUDE_PIN=%~2"
shift
shift
goto :parse

:help
echo.
echo Usage: %SELF% [status] [nolaunch] [dryrun] [nopause] [model NAME] [claude-version VER]
echo   no options      update Claude Code if needed, then start it on %MODEL%
echo   status          show version, model, credentials, and overrides; start nothing
echo   nolaunch        install or update only
echo   dryrun          print the commands without running them
echo   model           use another model, for example claude-opus-5-5
echo   claude-version  install a specific Claude Code version, for example 2.1.118
echo   nopause         do not wait for a key press at the end
exit /b %HELP_EXIT%

:parsed
echo.
echo ===== Claude Code on Anthropic's platform (%MODE%) =====
echo Repository: %REPO%
echo Model: %MODEL%
if defined DRYRUN echo DRY RUN: commands are printed, not executed.
echo.

call :claude
call :platform
call :credentials
call :versionlog
call :launch
goto :end

rem ---------------------------------------------------------------------------
:claude
echo [1/4] Claude Code
set "HAVE_CURL="
where curl.exe >nul 2>&1 && set "HAVE_CURL=1"
where claude >nul 2>&1 || if exist "%CLAUDE_BIN%\claude.exe" set "PATH=%CLAUDE_BIN%;%PATH%"
set "CLAUDE_FOUND="
where claude >nul 2>&1 && set "CLAUDE_FOUND=1"
if /i "%MODE%"=="status" goto :claude_status
if not defined CLAUDE_FOUND goto :claude_install
if defined CLAUDE_PIN goto :claude_pin
echo   Updating to the latest version
call :run claude update
if errorlevel 1 echo   WARNING: claude update reported a problem. Start claude and run /doctor for details.
goto :claude_done

:claude_install
if not defined HAVE_CURL goto :claude_fail
echo   Not installed. Downloading and running the official native installer.
call :run curl.exe -fsSL https://claude.ai/install.cmd -o "%TEMP%\claude-install.cmd"
if errorlevel 1 goto :claude_fail
call :run cmd /d /c "%TEMP%\claude-install.cmd"
if not defined DRYRUN del "%TEMP%\claude-install.cmd" >nul 2>&1
where claude >nul 2>&1 || if exist "%CLAUDE_BIN%\claude.exe" set "PATH=%CLAUDE_BIN%;%PATH%"
if defined DRYRUN goto :claude_afterinstall
where claude >nul 2>&1
if errorlevel 1 goto :claude_fail
:claude_afterinstall
if defined CLAUDE_PIN goto :claude_pin
goto :claude_done

:claude_pin
echo   Installing Claude Code version %CLAUDE_PIN%
call :run claude install %CLAUDE_PIN%
if errorlevel 1 echo   WARNING: installing version %CLAUDE_PIN% reported a problem.
goto :claude_done

:claude_status
if not defined CLAUDE_FOUND echo   not installed
if defined CLAUDE_FOUND call :run claude --version
goto :claude_warnduplicate

:claude_fail
echo   ERROR: Claude Code could not be installed. See the messages above.
set "FAIL=1"
exit /b 1

:claude_done
call :claudeversion
echo   Claude Code: !CLAUDE_VER!
:claude_warnduplicate
set "CLAUDE_PATH="
for /f "delims=" %%p in ('where claude 2^>nul') do if not defined CLAUDE_PATH set "CLAUDE_PATH=%%p"
if defined CLAUDE_PATH if not "!CLAUDE_PATH:WinGet=!"=="!CLAUDE_PATH!" echo   WARNING: the claude on your path comes from winget, which does not auto-update. Remove it with: winget uninstall Anthropic.ClaudeCode
exit /b 0

:claudeversion
set "CLAUDE_VER=not installed"
for /f "delims=" %%v in ('claude --version 2^>nul') do set "CLAUDE_VER=%%v"
exit /b 0

rem ---------------------------------------------------------------------------
:platform
echo [2/4] Use Anthropic's platform, not a local server
rem Settings that point Claude Code at LM Studio would send Sonnet requests to the wrong place.
set "ANTHROPIC_BASE_URL="
set "ANTHROPIC_AUTH_TOKEN="
set "ANTHROPIC_MODEL="
set "ANTHROPIC_DEFAULT_HAIKU_MODEL="
set "ANTHROPIC_DEFAULT_SONNET_MODEL="
set "ANTHROPIC_DEFAULT_OPUS_MODEL="
echo   Cleared local-server overrides for this session only.
for %%f in ("%USERPROFILE%\.claude\settings.json" "%REPO%\.claude\settings.json" "%REPO%\.claude\settings.local.json") do call :checksettings "%%~f"
exit /b 0

:checksettings
if not exist "%~1" exit /b 0
findstr /i /c:"ANTHROPIC_BASE_URL" "%~1" >nul 2>&1
if errorlevel 1 exit /b 0
echo   WARNING: %~1 sets ANTHROPIC_BASE_URL, which can still send requests to a local server.
echo            Remove that setting there when you want Anthropic's platform.
exit /b 0

rem ---------------------------------------------------------------------------
:credentials
echo [3/4] Credentials
if defined ANTHROPIC_API_KEY echo   ANTHROPIC_API_KEY is set. The value is not shown. Usage is billed to your Anthropic platform account.& exit /b 0
echo   ANTHROPIC_API_KEY is not set in this terminal.
echo   Either set it yourself, for example  setx ANTHROPIC_API_KEY your-key  and open a new terminal,
echo   or sign in once with  claude auth login  if you have not already.
exit /b 0

rem ---------------------------------------------------------------------------
:versionlog
if /i "%MODE%"=="status" exit /b 0
if defined DRYRUN exit /b 0
call :claudeversion
set "TAIL= claude=!CLAUDE_VER!"
if not exist "%REPO%\results" mkdir "%REPO%\results"
set "LASTTAIL="
if exist "%VERSION_LOG%" for /f "usebackq tokens=1* delims=|" %%a in (`findstr /c:"claude=" "%VERSION_LOG%"`) do set "LASTTAIL=%%b"
if "!LASTTAIL!"=="!TAIL!" exit /b 0
for /f %%t in ('powershell -NoProfile -Command "Get-Date -Format s"') do set "NOW=%%t"
set "LINE=!NOW! |!TAIL!"
>>"%VERSION_LOG%" echo !LINE!
echo   Recorded the version in results\tool-versions.log
exit /b 0

rem ---------------------------------------------------------------------------
:launch
echo [4/4] Start Claude Code on %MODEL%
if /i "%MODE%"=="status" echo   Skipped in status mode.& exit /b 0
if not defined LAUNCH echo   Skipped because nolaunch was given.& exit /b 0
if defined FAIL echo   Skipped because an earlier step failed.& exit /b 1
echo   Leave Claude Code with Ctrl+D or /exit.
pushd "%REPO%"
call :run claude --model %MODEL%
popd
if not defined DRYRUN set "LAUNCHED=1"
exit /b 0

rem ---------------------------------------------------------------------------
:run
if defined DRYRUN (echo   [dry run] %* & ver >nul) else (call %*)
exit /b %errorlevel%

rem ---------------------------------------------------------------------------
:end
echo.
if defined FAIL echo One or more steps failed. See the messages above.
if not defined FAIL echo Done.
if defined NOPAUSE goto :finish
rem After Claude Code exits there is nothing left to read, so only pause when it did not run.
if defined LAUNCHED goto :finish
echo !cmdcmdline! | find /i "/c" >nul
if not errorlevel 1 pause
:finish
if defined FAIL (endlocal & exit /b 1)
endlocal
exit /b 0

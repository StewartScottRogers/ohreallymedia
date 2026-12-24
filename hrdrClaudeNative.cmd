@echo off
REM  Pull this repository's changes first (Messages\README.md), then start this file again, because the
REM  pull may have replaced it. The brackets make cmd read all of it before the pull. It never stops the launch.
if defined MESSAGES_PULLED goto :messages_pulled
setlocal DisableDelayedExpansion
set "MESSAGES_PULLED=1"
set "GIT_DIR="
where git >nul 2>nul && if exist "%~dp0Messages\messages.sh" (
    git -C "%~dp0." -c "alias.messages=!sh Messages/messages.sh" messages pull
    call "%~f0" %*
    exit /b
)
endlocal
:messages_pulled
set "MESSAGES_PULLED="
REM  git reads GIT_DIR as the repository to use, and herdr would hand it on to every pane.
set "GIT_DIR="
setlocal EnableDelayedExpansion

REM  Anchor to this script's own folder so every step runs relative to where the
REM  .cmd lives, not the caller's current directory (%~dp0 is that folder, with a
REM  trailing backslash). This makes the launched herdr server and all path
REM  detection deterministic no matter where the script is invoked from.
cd /d "%~dp0"

REM =============================================================================
REM  hrdrClaudeNative.cmd  --  one-file portable Claude-in-herdr dev bootstrap
REM =============================================================================
REM
REM  WHAT THIS IS
REM  ------------
REM  A single, self-contained batch file. Email it to yourself, run it on a bare
REM  Windows machine, and in one execution it stands up a working dev environment
REM  for the Oh Really Media project -- no other files required.
REM
REM  It performs these steps, each a no-op if already satisfied:
REM
REM      [1/8] Ensure git            (winget, else a direct download)
REM      [2/8] Ensure Node.js / npm  (latest LTS: winget, else a direct download)
REM      [3/8] Ensure Claude Code    (installs/updates via npm)
REM      [4/8] Ensure ByteRover MCP  (installs/updates brv, registers it with Claude)
REM      [5/8] Ensure herdr          (installs/updates the terminal multiplexer)
REM      [6/8] Clone / update repo   (into %USERPROFILE%\ohreallymedia)
REM      [7/8] Ensure herdr server   (starts a compatible one if needed)
REM      [8/8] Launch Claude         (as a tracked pane anchored to the repo)
REM
REM  Claude shows up as a tracked "Claude" pane in herdr's sidebar; its live state
REM  (idle / working / blocked) is reported by herdr's native Claude integration
REM  hook. Step [5/8] guarantees both the "claude" and "copilot" integration hooks
REM  are installed, running each install unless status confirms it already is.
REM
REM  WHERE IT RUNS THE REPO FROM
REM  ---------------------------
REM  * Launched from inside ANY git checkout -> uses that checkout as-is, whatever
REM    repository it belongs to. No path in this file is hard-coded.
REM  * Launched from anywhere else (e.g. Downloads) -> clones a fresh copy into
REM    %USERPROFILE%\ohreallymedia.
REM
REM  REQUIREMENTS ON A BARE MACHINE
REM  ------------------------------
REM  * Windows 10 1809+ or Windows 11, and an internet connection. Nothing else has
REM    to be installed first.
REM  * git and Node.js are installed with winget when they are absent; those installs
REM    may raise a UAC prompt. If winget is missing or fails, or the prompt is
REM    declined, private copies are downloaded from the official git-for-windows and
REM    nodejs.org releases, checked against their published SHA-256, and unpacked
REM    into %LOCALAPPDATA%\ohreallymedia-tools (no admin rights needed).
REM  * npm downloads Claude Code and ByteRover with every Node.js library they use.
REM  * The repo is public, so cloning needs no credentials.
REM  * Claude Code will ask you to sign in on first run -- that cannot be baked in.
REM
REM  CUSTOMISING THE MODEL
REM  ---------------------
REM      setx CLAUDE_MODEL "claude-opus-5-5"
REM  (default below is "opus", a moving alias Claude Code resolves to the newest
REM   Opus release at launch -- today Opus 5.5 -- so this script does not go stale
REM   when a better model ships. Set CLAUDE_MODEL to pin an exact id instead.)
REM
REM  IMPLEMENTATION NOTE
REM  -------------------
REM  Batch has no exceptions, so every fatal condition sets ERRMSG and jumps to the
REM  ":die" handler at the bottom, which prints the message, keeps the window open
REM  (so a double-click user can read it), and exits with code 1.
REM =============================================================================


REM -----------------------------------------------------------------------------
REM  Configuration
REM -----------------------------------------------------------------------------
if not defined CLAUDE_MODEL set "CLAUDE_MODEL=opus"
REM  How long Claude waits for an MCP server to start, in milliseconds. ByteRover's
REM  "brv mcp" (step 4) takes about 20s to answer, more on a busy machine, past
REM  Claude's 30s default; step 8 forwards this into Claude's pane.
if not defined MCP_TIMEOUT set "MCP_TIMEOUT=90000"
set "REPO_URL=https://github.com/StewartScottRogers/ohreallymedia.git"
set "DEFAULT_REPO_DIR=%USERPROFILE%\ohreallymedia"
REM  The herdr workspace Claude always opens in. Step 7 reuses the workspace with
REM  this label, or creates it when none exists yet.
set "HERDR_WORKSPACE_LABEL=Oh Really Media"

REM  Decide which checkout to use. %~dp0 is the folder this script lives in (with a
REM  trailing backslash, which we strip so the path quotes cleanly later). If that
REM  folder is any git checkout we use it in place -- nothing here is tied to one
REM  project -- otherwise we fall back to the clone location and clone in step 5.
set "SELF_DIR=%~dp0"
if "%SELF_DIR:~-1%"=="\" set "SELF_DIR=%SELF_DIR:~0,-1%"
set "REPO_DIR=%DEFAULT_REPO_DIR%"
if exist "%SELF_DIR%\.git" set "REPO_DIR=%SELF_DIR%"

REM  Where the private copies of git and Node.js go when winget cannot install them.
set "TOOLS_DIR=%LOCALAPPDATA%\ohreallymedia-tools"

REM  winget is the first choice for installing git and Node.js. Locate it once; a
REM  blank WINGET means "not available", so the direct downloads are used instead.
set "WINGET="
where winget >nul 2>nul && set "WINGET=winget"


REM -----------------------------------------------------------------------------
REM  [1/8]  Ensure git  (needed to clone the repo)
REM -----------------------------------------------------------------------------
REM  Prefer git on PATH; otherwise try its default install location. Only if both
REM  miss do we install it, then look again (a fresh winget install does not update
REM  THIS session's PATH, so we must probe the known path directly).
echo [1/8] Checking for git ...
set "GIT="
where git >nul 2>nul && set "GIT=git"
if not defined GIT if exist "%ProgramFiles%\Git\cmd\git.exe" set "GIT=%ProgramFiles%\Git\cmd\git.exe"
if defined GIT goto :git_ready

if exist "%TOOLS_DIR%\git.txt" goto :git_portable
if not defined WINGET goto :git_portable
echo       git not found - installing via winget ...
winget install -e --id Git.Git --silent --accept-package-agreements --accept-source-agreements
REM  A fresh winget install does not refresh THIS session's PATH, so extend it to
REM  git's install dir and then locate git (by PATH lookup, or the known path).
set "PATH=%PATH%;%ProgramFiles%\Git\cmd"
where git >nul 2>nul && set "GIT=git"
if not defined GIT if exist "%ProgramFiles%\Git\cmd\git.exe" set "GIT=%ProgramFiles%\Git\cmd\git.exe"
if defined GIT goto :git_ready

:git_portable
call :portable_git
if defined GIT_PORTABLE_DIR set "GIT=%GIT_PORTABLE_DIR%\cmd\git.exe"
if defined GIT_PORTABLE_DIR set "PATH=%GIT_PORTABLE_DIR%\cmd;%PATH%"

:git_ready
if not defined GIT (
    set "ERRMSG=git could not be installed or downloaded. Check your network connection and the output above, then retry."
    goto :die
)


REM -----------------------------------------------------------------------------
REM  [2/8]  Ensure Node.js / npm  (needed to install Claude Code), then update it
REM -----------------------------------------------------------------------------
echo [2/8] Checking for Node.js / npm ...
set "NPM="
where npm >nul 2>nul && set "NPM=npm"
if not defined NPM if exist "%ProgramFiles%\nodejs\npm.cmd" set "NPM=%ProgramFiles%\nodejs\npm.cmd"
if defined NPM goto :node_ready

if exist "%TOOLS_DIR%\node.txt" goto :node_portable
if not defined WINGET goto :node_portable
echo       Node.js not found - installing via winget ...
winget install -e --id OpenJS.NodeJS.LTS --silent --accept-package-agreements --accept-source-agreements
REM  Extend PATH to Node's install dir (winget will not refresh it this session),
REM  then locate npm (by PATH lookup, or the known path).
set "PATH=%PATH%;%ProgramFiles%\nodejs"
where npm >nul 2>nul && set "NPM=npm"
if not defined NPM if exist "%ProgramFiles%\nodejs\npm.cmd" set "NPM=%ProgramFiles%\nodejs\npm.cmd"
if not defined NPM goto :node_portable

:node_ready
REM  Put Node and the npm global-bin directory on THIS session's PATH. This matters
REM  twice over: `claude` resolves here, and it also resolves inside the herdr
REM  server (and its panes) that we launch later, because a freshly started server
REM  inherits this console's environment.
set "PATH=%PATH%;%ProgramFiles%\nodejs;%APPDATA%\npm"

REM  Bring Node.js up to the newest LTS release listed on nodejs.org. Best-effort:
REM  every failure (offline, UAC declined, no winget) only warns, and the launch
REM  carries on with the version already installed. Two cases are left alone:
REM    * node on PATH is not the one in Program Files (nvm, fnm, volta, ...), since
REM      installing over it would only add a second copy beside it.
REM    * node.exe is in use. The silent installer can close running programs, which
REM      would kill dev servers and the MCP servers of other open Claude sessions.
REM  NODE_CHECK becomes "current", "busy <version>", "update <version>", or stays
REM  blank when the check itself failed.
set "NODE_EXE=%ProgramFiles%\nodejs\node.exe"
set "NODE_ON_PATH="
for %%N in (node.exe) do set "NODE_ON_PATH=%%~$PATH:N"
if /I not "%NODE_ON_PATH%"=="%NODE_EXE%" (
    echo       Node.js is managed outside "%ProgramFiles%\nodejs" - not updating it.
    goto :node_done
)
set "NODE_CHECK="
set "NODE_LATEST="
for /f "usebackq tokens=1,2" %%A in (`powershell -NoProfile -Command "$ErrorActionPreference = 'Stop'; [Net.ServicePointManager]::SecurityProtocol = 'Tls12'; $have = (& $env:NODE_EXE --version).TrimStart('v'); $want = (Invoke-RestMethod https://nodejs.org/dist/index.json -TimeoutSec 15 | ForEach-Object { $_ } | Where-Object { $_.lts } | Select-Object -First 1).version.TrimStart('v'); if ([version]$have -ge [version]$want) { 'current' } elseif (Get-Process node -ErrorAction SilentlyContinue | Where-Object { $_.Path -eq $env:NODE_EXE }) { 'busy ' + $want } else { 'update ' + $want }" 2^>nul`) do (
    set "NODE_CHECK=%%A"
    set "NODE_LATEST=%%B"
)
if not defined NODE_CHECK (
    echo       WARNING: could not check for a newer Node.js; keeping the installed one.
    goto :node_done
)
if "%NODE_CHECK%"=="current" (
    echo       Node.js is up to date.
    goto :node_done
)
if "%NODE_CHECK%"=="busy" (
    echo       WARNING: Node.js %NODE_LATEST% LTS is available, but node.exe is in use. To update,
    echo       close all Claude sessions and dev servers, then run this script again.
    goto :node_done
)
if not defined WINGET (
    echo       WARNING: Node.js %NODE_LATEST% LTS is available, but winget is not, so it was not updated.
    goto :node_done
)
echo       updating Node.js to %NODE_LATEST% LTS ...
REM  The LTS package replaces whichever older Node.js is in Program Files, including
REM  one installed from a pinned package such as OpenJS.NodeJS.22.
%WINGET% install -e --id OpenJS.NodeJS.LTS --silent --accept-package-agreements --accept-source-agreements
if errorlevel 1 echo       WARNING: the Node.js update did not complete; see winget's output above.

:node_done
REM  ByteRover needs Node.js 20 or newer. If the Node.js found here is older, or does
REM  not run (a half-finished update, say), use a private copy for this session and
REM  leave the installed one alone.
call node -e "process.exit(parseInt(process.versions.node) >= 20 ? 0 : 1)" >nul 2>nul
if not errorlevel 1 goto :node_usable
echo       the installed Node.js does not run or is older than version 20.

:node_portable
call :portable_node
if not defined NODE_DIR (
    set "ERRMSG=Node.js could not be installed or downloaded. Check your network connection and the output above, then retry."
    goto :die
)
REM  The zip build of Node.js would put global packages inside its own folder; send
REM  them to the usual per-user folder, as the installed build does.
set "npm_config_prefix=%APPDATA%\npm"
set "PATH=%NODE_DIR%;%PATH%;%APPDATA%\npm"

:node_usable
REM  Call npm by its full path from here on: a quoted bare "npm" makes npm.cmd look
REM  for npm in the CURRENT folder.
set "NPM="
for /f "delims=" %%N in ('where npm.cmd 2^>nul') do if not defined NPM set "NPM=%%N"
if not defined NPM (
    set "ERRMSG=npm was not found next to Node.js. Reinstall Node.js LTS from nodejs.org, then retry."
    goto :die
)
if not exist "%APPDATA%\npm" mkdir "%APPDATA%\npm"


REM -----------------------------------------------------------------------------
REM  [3/8]  Ensure Claude Code  (npm global package), then update it
REM -----------------------------------------------------------------------------
REM  Missing, or present but unable to run (an interrupted install) -> install.
REM  Working -> best-effort update (an offline failure is swallowed so the launch
REM  still proceeds on the version already installed).
REM  Claude Code's program file is an optional npm package that an install script
REM  puts in place, so the flags below override npm settings that would skip either.
echo [3/8] Checking for Claude Code ...
call claude --version >nul 2>nul
if not errorlevel 1 goto :claude_update

echo       installing Claude Code via npm ...
call "%NPM%" install -g @anthropic-ai/claude-code@latest --include=optional --ignore-scripts=false --allow-scripts=@anthropic-ai/claude-code
if errorlevel 1 (
    set "ERRMSG=npm could not install Claude Code ^(exit code !ERRORLEVEL!^). Check your network connection and npm's output above, then retry."
    goto :die
)
call claude --version >nul 2>nul
if errorlevel 1 (
    set "ERRMSG=Claude Code was installed but does not run. See npm's output above, then retry."
    goto :die
)
goto :claude_ready

:claude_update
echo       updating Claude Code ...
call claude update 2>nul

:claude_ready


REM -----------------------------------------------------------------------------
REM  [4/8]  Ensure the ByteRover MCP server, update it, register it with Claude
REM -----------------------------------------------------------------------------
REM  ByteRover (npm byterover-cli, command "brv"; the successor of the deprecated
REM  cipher, https://mcpmarket.com/server/cipher) gives Claude a project context
REM  tree over MCP: "brv mcp" serves the brv-query and brv-curate tools. It is
REM  installed into its own folder, not npm's global one: a global install of a
REM  large tree on Windows fails with ENOTEMPTY. Every launch reinstalls @latest,
REM  so it stays current (the first install takes several minutes).
REM
REM  Claude is pointed at brv's script by full path, and at node by full path too
REM  when it is the private copy, which is not on the PATH of other programs. The
REM  registration is user-wide and redone on every launch, so it always names the
REM  current install; the old "cipher" registration is removed.
REM  brv's LLM provider is set once with "brv providers connect" (or "brv webui").
REM  Any failure here only warns: Claude still starts.
echo [4/8] Ensuring the ByteRover MCP server ...
set "BRV_DIR=%LOCALAPPDATA%\byterover-cli"
set "BRV_ENTRY=%BRV_DIR%\node_modules\byterover-cli\bin\run.js"
if not exist "%BRV_DIR%" mkdir "%BRV_DIR%"
call "%NPM%" install --prefix "%BRV_DIR%" byterover-cli@latest --include=optional --ignore-scripts=false --no-audit --no-fund --loglevel=error
if errorlevel 1 echo       WARNING: npm did not finish installing ByteRover; see its output above.
if not exist "%BRV_ENTRY%" (
    echo       WARNING: ByteRover could not be installed; Claude will start without it.
    goto :byterover_ready
)
set "BRV_NODE=node"
if defined NODE_DIR set "BRV_NODE=%NODE_DIR%\node.exe"
call claude mcp remove cipher -s user >nul 2>nul
call claude mcp remove byterover -s user >nul 2>nul
call claude mcp add byterover -s user -- "%BRV_NODE%" "%BRV_ENTRY%" mcp >nul
if errorlevel 1 echo       WARNING: ByteRover could not be registered with Claude.

:byterover_ready


REM -----------------------------------------------------------------------------
REM  [5/8]  Ensure herdr, update it, and install its Claude integration hook
REM -----------------------------------------------------------------------------
REM  Locate herdr on PATH first, then at its default install location. If missing,
REM  run the official Windows installer (a PowerShell script that drops versioned
REM  binaries under %USERPROFILE%\.herdr and points %LOCALAPPDATA%\Programs\Herdr\
REM  bin at the current one), then probe the known path again.
echo [5/8] Checking for herdr ...
set "HERDR="
where herdr >nul 2>nul && set "HERDR=herdr"
if not defined HERDR if exist "%LOCALAPPDATA%\Programs\Herdr\bin\herdr.exe" set "HERDR=%LOCALAPPDATA%\Programs\Herdr\bin\herdr.exe"
if defined HERDR goto :herdr_ready

echo       herdr not found - installing ...
powershell -ExecutionPolicy Bypass -NoProfile -Command "irm https://herdr.dev/install.ps1 | iex"
where herdr >nul 2>nul && set "HERDR=herdr"
if not defined HERDR if exist "%LOCALAPPDATA%\Programs\Herdr\bin\herdr.exe" set "HERDR=%LOCALAPPDATA%\Programs\Herdr\bin\herdr.exe"

:herdr_ready
if not defined HERDR (
    set "ERRMSG=herdr could not be installed or located. Install it from herdr.dev, or add its bin directory to PATH, then retry."
    goto :die
)

REM  Keep herdr current (best-effort; ignore failures on an offline/pinned box).
echo       updating herdr ...
"%HERDR%" update 2>nul

REM  Guarantee both native integration hooks are installed -- "claude" so the pane
REM  reports Claude's state in the sidebar, and "copilot" alongside it. Each is
REM  ensured idempotently: we install unless `integration status` EXPLICITLY reports
REM  that hook as already installed, so any uncertainty (unreadable status, changed
REM  wording) errs on the side of running the install rather than skipping it. An
REM  already-installed hook that status confirms is left untouched (no needless churn).
call :ensure_integration claude
call :ensure_integration copilot


REM -----------------------------------------------------------------------------
REM  [6/8]  Clone or update the repo  (skipped when using an in-place checkout)
REM -----------------------------------------------------------------------------
REM  We only touch the DEFAULT clone location. If REPO_DIR points at a checkout the
REM  script was launched from, we leave that working tree strictly alone.
echo [6/8] Preparing the repository ...
if /I not "%REPO_DIR%"=="%DEFAULT_REPO_DIR%" goto :repo_ready

if exist "%REPO_DIR%\.git" (
    echo       updating existing checkout ...
    "%GIT%" -C "%REPO_DIR%" pull --ff-only
) else (
    echo       cloning into "%REPO_DIR%" ...
    "%GIT%" clone "%REPO_URL%" "%REPO_DIR%"
    if errorlevel 1 (
        set "ERRMSG=could not clone %REPO_URL%. Check your network connection and retry."
        goto :die
    )
)

:repo_ready
if not exist "%REPO_DIR%\.git" (
    set "ERRMSG=no repo checkout found at %REPO_DIR%."
    goto :die
)

REM  List the messages from the linked repositories (Messages\README.md). This never stops the launch.
REM  Delayed expansion is off for it, because it would swallow the "!" that makes git run its own shell.
setlocal DisableDelayedExpansion
if exist "%REPO_DIR%\Messages\messages.sh" "%GIT%" -C "%REPO_DIR%" -c "alias.messages=!sh Messages/messages.sh" messages check
endlocal


REM -----------------------------------------------------------------------------
REM  [7/8]  Ensure a COMPATIBLE herdr server is running to host the pane
REM -----------------------------------------------------------------------------
REM  A server from an older herdr build still answers "status: running" but also
REM  "private_protocol_compatible: no" (its wire protocol is older than this
REM  client's). Every pane/agent API call against such a server fails with
REM  protocol_mismatch, so we treat "running but not compatible" as not-ready: stop
REM  it here, then fall through to start a fresh one on the current build.
REM
REM  We match private_protocol_compatible specifically, NOT a bare "compatible: yes".
REM  findstr /C: is a substring match and the status output also carries an
REM  "endpoint_compatible:" line, so a bare pattern would match that instead and a
REM  server with a stale private protocol would sail through the check.
echo [7/8] Ensuring a herdr server is running ...
set "SRV_RUNNING="
set "SRV_COMPAT="
"%HERDR%" status server 2>nul | findstr /I /C:"status: running" >nul && set "SRV_RUNNING=1"
"%HERDR%" status server 2>nul | findstr /I /C:"private_protocol_compatible: yes" >nul && set "SRV_COMPAT=1"
if defined SRV_RUNNING if defined SRV_COMPAT goto :server_ready

if defined SRV_RUNNING if not defined SRV_COMPAT (
    echo       restarting outdated herdr server ^(protocol mismatch^) ...
    "%HERDR%" server stop >nul 2>nul
)

echo       starting a herdr session ...
start "herdr" "%HERDR%"
set "STARTED_HERDR=1"

REM  Wait (up to ~20s) for the server to accept API calls. "Ready" means both the
REM  server reports running AND `pane list` returns a pane, i.e. the session is
REM  fully up rather than merely mid-boot.
for /l %%i in (1,1,20) do (
    "%HERDR%" status server 2>nul | findstr /I /C:"status: running" >nul
    if not errorlevel 1 (
        "%HERDR%" pane list 2>nul | findstr /I /C:"pane_id" >nul
        if not errorlevel 1 goto :server_ready
    )
    timeout /t 1 /nobreak >nul 2>&1
)
set "ERRMSG=herdr did not become ready in time."
goto :die


REM -----------------------------------------------------------------------------
REM  [8/8]  Launch Claude as a tracked pane inside herdr
REM -----------------------------------------------------------------------------
:server_ready
echo [8/8] Launching Claude in herdr ...

REM  Choose a friendly, incrementing tab label ("Claude", "Claude 2", ...) by
REM  counting the claude agents herdr already tracks. The agent itself is
REM  identified by detection (herdr's integration hook), not by this label, so the
REM  label is display-only. PowerShell parses herdr's JSON API output for the count.
REM  Every value handed to PowerShell here and below is read from the environment
REM  ($env:HERDR, $env:REPO_DIR, ...) rather than pasted into a quoted string, so a
REM  path or label containing an apostrophe cannot end the string early.
set "CLAUDE_COUNT=0"
for /f "usebackq delims=" %%N in (`powershell -NoProfile -Command "@((& $env:HERDR agent list | ConvertFrom-Json).result.agents | Where-Object { $_.agent -eq 'claude' }).Count"`) do set "CLAUDE_COUNT=%%N"
set /a LABEL_N=CLAUDE_COUNT+1
REM  Put the containing folder's name in the tab caption so Claude tabs opened on
REM  different checkouts/folders are easy to tell apart. %%~nxI is the last path
REM  component of REPO_DIR (the tab's --cwd), i.e. the folder name.
for %%I in ("%REPO_DIR%") do set "REPO_NAME=%%~nxI"
if "%LABEL_N%"=="1" (set "AGENT_LABEL=Claude - %REPO_NAME%") else (set "AGENT_LABEL=Claude %LABEL_N% - %REPO_NAME%")

REM  Create the pane that will host Claude. Newer herdr (protocol 17+) redesigned
REM  the launch flow: `agent start` now attaches to an EXISTING pane by id, and the
REM  cwd/env options moved onto pane/tab creation. So we create a labelled tab
REM  anchored to the repo (with CLAUDE_MODEL forwarded into its environment) and
REM  read the new pane's id out of the JSON response.
REM
REM  The tab always goes into the workspace labelled HERDR_WORKSPACE_LABEL
REM  ("Oh Really Media"), never into whichever workspace happens to be focused. If that
REM  workspace does not exist yet it is created, and its own first tab hosts
REM  Claude (renamed to the agent label) so no empty tab is left behind. Either
REM  way the workspace is then focused so Claude is on screen.
set "PANE_ID="
for /f "usebackq delims=" %%P in (`powershell -NoProfile -Command "$ws = @((& $env:HERDR workspace list | ConvertFrom-Json).result.workspaces | Where-Object { $_.label -eq $env:HERDR_WORKSPACE_LABEL })[0]; if ($ws) { $r = (& $env:HERDR tab create --workspace $ws.workspace_id --cwd $env:REPO_DIR --env ('CLAUDE_MODEL=' + $env:CLAUDE_MODEL) --env ('MCP_TIMEOUT=' + $env:MCP_TIMEOUT) --label $env:AGENT_LABEL --focus | ConvertFrom-Json).result } else { $r = (& $env:HERDR workspace create --cwd $env:REPO_DIR --env ('CLAUDE_MODEL=' + $env:CLAUDE_MODEL) --env ('MCP_TIMEOUT=' + $env:MCP_TIMEOUT) --label $env:HERDR_WORKSPACE_LABEL --focus | ConvertFrom-Json).result; & $env:HERDR tab rename $r.tab.tab_id $env:AGENT_LABEL | Out-Null }; & $env:HERDR workspace focus $r.root_pane.workspace_id | Out-Null; $r.root_pane.pane_id"`) do set "PANE_ID=%%P"
if not defined PANE_ID (
    set "ERRMSG=herdr could not create a pane for Claude."
    goto :die
)

REM  Start Claude by TYPING its command into the pane's shell. We deliberately do
REM  not use `agent start --kind claude`: on Windows that spawns the agent via
REM  PowerShell's Start-Process, which cannot execute the npm `claude.cmd` shim
REM  ("%1 is not a valid Win32 application"). Typing the command runs Claude through
REM  the shell exactly as a human would, and herdr's integration hook then detects
REM  it and tracks the pane. These are the flags the old RunClaude.cmd used, now
REM  inlined so no companion file is needed.
REM
REM  wait-output first blocks until the pane's shell prints a prompt (a ">"), so we
REM  do not fire keystrokes into a shell that has not finished starting.
"%HERDR%" pane wait-output "%PANE_ID%" --match ">" --timeout 15000 >nul 2>nul
"%HERDR%" pane send-text "%PANE_ID%" "claude --model %CLAUDE_MODEL% --dangerously-skip-permissions --verbose"
"%HERDR%" pane send-keys "%PANE_ID%" Enter
if errorlevel 1 (
    set "ERRMSG=herdr could not launch Claude in the pane."
    goto :die
)


REM -----------------------------------------------------------------------------
REM  Done -- attach this console to the herd, unless we opened a new window for it
REM -----------------------------------------------------------------------------
REM  If we started the server ourselves it came up in its own new window, so there
REM  is nothing to attach here -- just point the user at that window and exit. If a
REM  server was already running, we attach this console to it so Claude is right in
REM  front of the user (detach later with the herdr prefix, Ctrl+B then d).
if defined STARTED_HERDR (
    echo.
    echo %AGENT_LABEL% is running in the new herdr window - switch to it.
    endlocal
    exit /b 0
)
echo.
echo Attaching to the herd ^(detach with the herdr prefix, Ctrl+B then d^) ...
"%HERDR%"
endlocal
exit /b 0


REM -----------------------------------------------------------------------------
REM  Fatal-error handler (reached only via "goto :die" with ERRMSG set)
REM -----------------------------------------------------------------------------
:die
echo.
echo ERROR: %ERRMSG%
echo.
pause
endlocal
exit /b 1


REM -----------------------------------------------------------------------------
REM  :ensure_integration <name>  --  guarantee `herdr integration install <name>`
REM  has run. Skips the install ONLY when `integration status` explicitly reports
REM  that hook as present; every other outcome (not installed, unknown, unreadable
REM  status) falls through to the install, which herdr treats as idempotent.
REM
REM  herdr words a present hook as "<name>: current (vN)" and only says "installed"
REM  in older builds, so we accept BOTH spellings -- findstr treats several /C:
REM  patterns as an OR. Each regex is "<name>:" + optional spaces + the word, so the
REM  "<name>: not installed" line does NOT satisfy it (the "not" breaks the match).
REM -----------------------------------------------------------------------------
:ensure_integration
"%HERDR%" integration status 2>nul | findstr /I /R /C:"%~1: *current" /C:"%~1: *installed" >nul
if not errorlevel 1 (
    echo       herdr %~1 integration already installed
    goto :eof
)
echo       installing herdr %~1 integration hook ...
"%HERDR%" integration install %~1
goto :eof


REM -----------------------------------------------------------------------------
REM  :portable_node  --  set NODE_DIR to a private copy of the latest Node.js LTS,
REM  downloading it when that version is not there yet. Each version has its own
REM  folder, so an update never touches files a running session is using. node.txt
REM  names the folder in use and is written only once that copy has been shown to
REM  run; when the download fails, the previous copy is used. NODE_DIR stays blank
REM  if there is none.
REM -----------------------------------------------------------------------------
:portable_node
set "NODE_DIR="
set "NODE_FOLDER="
echo       using a private copy of Node.js LTS (downloaded from nodejs.org if needed) ...
powershell -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference = 'Stop'; $ProgressPreference = 'SilentlyContinue'; [Net.ServicePointManager]::SecurityProtocol = 'Tls12'; $arch = if ($env:PROCESSOR_ARCHITECTURE -eq 'ARM64') { 'arm64' } else { 'x64' }; $v = (Invoke-RestMethod https://nodejs.org/dist/index.json -TimeoutSec 30 | ForEach-Object { $_ } | Where-Object { $_.lts } | Select-Object -First 1).version; $name = 'node-' + $v + '-win-' + $arch; $marker = Join-Path $env:TOOLS_DIR 'node.txt'; if ((Test-Path $marker) -and (Get-Content $marker) -eq $name -and (Test-Path (Join-Path $env:TOOLS_DIR ($name + '\npm.cmd')))) { exit 0 }; New-Item -ItemType Directory -Force $env:TOOLS_DIR | Out-Null; $zip = Join-Path $env:TOOLS_DIR ($name + '.zip'); $base = 'https://nodejs.org/dist/' + $v + '/'; Invoke-WebRequest ($base + $name + '.zip') -OutFile $zip -UseBasicParsing; $line = (Invoke-RestMethod ($base + 'SHASUMS256.txt')) -split '\n' | Where-Object { $_.Trim().EndsWith('  ' + $name + '.zip') }; if (-not $line -or $line.Substring(0, 64) -ne (Get-FileHash $zip -Algorithm SHA256).Hash) { Remove-Item $zip; throw 'the Node.js download does not match its published SHA-256' }; & (Join-Path $env:SystemRoot 'System32\tar.exe') -xf $zip -C $env:TOOLS_DIR; if ($LASTEXITCODE) { throw 'the Node.js download could not be unpacked' }; Remove-Item $zip; & (Join-Path $env:TOOLS_DIR ($name + '\node.exe')) --version | Out-Null; if ($LASTEXITCODE) { throw 'the downloaded Node.js does not run' }; Set-Content $marker $name -Encoding ASCII"
if errorlevel 1 echo       WARNING: the Node.js download did not complete; see the message above.
if exist "%TOOLS_DIR%\node.txt" set /p NODE_FOLDER=<"%TOOLS_DIR%\node.txt"
if defined NODE_FOLDER if exist "%TOOLS_DIR%\%NODE_FOLDER%\npm.cmd" set "NODE_DIR=%TOOLS_DIR%\%NODE_FOLDER%"
goto :eof


REM -----------------------------------------------------------------------------
REM  :portable_git  --  set GIT_PORTABLE_DIR to a private copy of Git for Windows, downloading
REM  it the first time. This is the PortableGit build, which includes the Git Bash
REM  that Claude Code uses. git.txt works like node.txt above; an existing copy is
REM  kept as it is. GIT_PORTABLE_DIR stays blank if git could not be downloaded.
REM -----------------------------------------------------------------------------
:portable_git
set "GIT_PORTABLE_DIR="
set "GIT_FOLDER="
if exist "%TOOLS_DIR%\git.txt" set /p GIT_FOLDER=<"%TOOLS_DIR%\git.txt"
if defined GIT_FOLDER if exist "%TOOLS_DIR%\%GIT_FOLDER%\cmd\git.exe" goto :portable_git_found
echo       downloading a private copy of Git for Windows from github.com ...
powershell -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference = 'Stop'; $ProgressPreference = 'SilentlyContinue'; [Net.ServicePointManager]::SecurityProtocol = 'Tls12'; $arch = if ($env:PROCESSOR_ARCHITECTURE -eq 'ARM64') { 'arm64' } else { '64-bit' }; $asset = (Invoke-RestMethod https://api.github.com/repos/git-for-windows/git/releases/latest -TimeoutSec 30).assets | Where-Object { $_.name -like ('PortableGit-*-' + $arch + '.7z.exe') } | Select-Object -First 1; if (-not $asset) { throw 'no PortableGit download was found in the latest release' }; New-Item -ItemType Directory -Force $env:TOOLS_DIR | Out-Null; $name = $asset.name -replace '\.7z\.exe$', ''; $exe = Join-Path $env:TOOLS_DIR $asset.name; $dir = Join-Path $env:TOOLS_DIR $name; Invoke-WebRequest $asset.browser_download_url -OutFile $exe -UseBasicParsing; if ($asset.digest -ne ('sha256:' + (Get-FileHash $exe -Algorithm SHA256).Hash)) { Remove-Item $exe; throw 'the git download does not match its published SHA-256' }; $q = [string][char]34; Start-Process $exe -ArgumentList ('-y -o' + $q + $dir + $q) -Wait; Remove-Item $exe; & (Join-Path $dir 'cmd\git.exe') --version | Out-Null; if ($LASTEXITCODE) { throw 'the downloaded git does not run' }; Set-Content (Join-Path $env:TOOLS_DIR 'git.txt') $name -Encoding ASCII"
if errorlevel 1 echo       WARNING: the git download did not complete; see the message above.
if exist "%TOOLS_DIR%\git.txt" set /p GIT_FOLDER=<"%TOOLS_DIR%\git.txt"
:portable_git_found
if defined GIT_FOLDER if exist "%TOOLS_DIR%\%GIT_FOLDER%\cmd\git.exe" set "GIT_PORTABLE_DIR=%TOOLS_DIR%\%GIT_FOLDER%"
goto :eof

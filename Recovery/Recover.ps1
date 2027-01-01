# Takes a new or out-of-date Windows computer as far as Claude, ready to recover the dark factory.
# Safe to run again after any failure. Runs in Windows PowerShell 5.1.
param(
    [string]$Root,
    [string]$ClaudeHome = (Join-Path $env:USERPROFILE '.claude'),
    # For testing: leave out installing, the backup schedule and starting Claude.
    [switch]$NoInstall,
    [switch]$NoSchedule,
    [switch]$NoLaunch
)
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12

function Step($text) { ''; "== $text" }
function Update-Path {
    $paths = [Environment]::GetEnvironmentVariable('Path', 'Machine'), [Environment]::GetEnvironmentVariable('Path', 'User'), $env:Path
    $env:Path = (($paths -join ';') -split ';' | Where-Object { $_ } | Select-Object -Unique) -join ';'
}
function Has($name) { [bool](Get-Command $name -ErrorAction SilentlyContinue) }
function Assert-Ok($what) { if ($LASTEXITCODE -ne 0) { throw "$what failed. Fix what it says above, then run Recover.cmd again." } }

Update-Path
if (-not $NoInstall) {
    Step 'winget'
    if (-not (Has winget)) {
        Install-PackageProvider -Name NuGet -Force -Scope CurrentUser | Out-Null
        Install-Module -Name Microsoft.WinGet.Client -Force -Scope CurrentUser -Repository PSGallery
        Repair-WinGetPackageManager
        Update-Path
    }
    if (-not (Has winget)) { throw "Install 'App Installer' from the Microsoft Store, then run Recover.cmd again." }

    Step 'Git and GitHub CLI'
    foreach ($tool in @(@('git', 'Git.Git'), @('gh', 'GitHub.cli'))) {
        if (-not (Has $tool[0])) {
            winget install -e --id $tool[1] --silent --accept-package-agreements --accept-source-agreements
            Update-Path
        }
        if (-not (Has $tool[0])) { throw "$($tool[1]) did not install." }
    }
}

if (-not $NoInstall) {
    Step 'Your passwords'
    $chrome = "$env:ProgramFiles\Google\Chrome\Application\chrome.exe"
    do { $answer = "$(Read-Host 'Are your passwords in Google Chrome? y installs and opens it, n skips [y/n]')".Trim() }
    until ($answer -match '^[yn]')
    if ($answer -match '^y') {
        if (-not (Test-Path $chrome)) { winget install -e --id Google.Chrome --silent --accept-package-agreements --accept-source-agreements }
        if (Test-Path $chrome) {
            $env:BROWSER = $chrome
            Start-Process $chrome 'https://accounts.google.com'
            Read-Host 'Sign in to Google in Chrome so that your passwords arrive, then press Enter' | Out-Null
        }
    }
}

Step 'Sign in to GitHub'
$ErrorActionPreference = 'Continue'
gh auth status *> $null
if ($LASTEXITCODE -ne 0) { gh auth login --hostname github.com --git-protocol https --web; Assert-Ok 'The GitHub sign-in' }
gh auth setup-git; Assert-Ok 'Setting up git for GitHub'
$ErrorActionPreference = 'Stop'

Step 'Download the publisher and the private notes'
$common = Join-Path $PSScriptRoot 'Common.ps1'
if (-not (Test-Path $common)) {
    $common = Join-Path $env:TEMP 'DarkFactory-Common.ps1'
    Invoke-WebRequest -UseBasicParsing https://raw.githubusercontent.com/StewartScottRogers/ohreallymedia/main/Recovery/Common.ps1 -OutFile $common
}
. $common
if (-not $Root) { $Root = Select-ReposFolder }
Assert-NoSession $Root
New-Item -ItemType Directory -Force $Root | Out-Null
$saved = Join-Path $Root "_saved\$(Get-Date -Format yyyyMMdd-HHmmss)"
$ErrorActionPreference = 'Continue'
foreach ($name in 'ohreallymedia', 'BookIdeas-Public') {
    if (-not (Sync-Checkout "https://github.com/StewartScottRogers/$name.git" (Join-Path $Root $name) $saved -UseGh)) {
        if ($name -eq 'ohreallymedia') { throw "$name could not be downloaded. Fix what it says above, then run Recover.cmd again." }
        "  The factory's notes are not open to this account; carrying on without them."
    }
}
$ErrorActionPreference = 'Stop'
$recovery = Join-Path $Root 'ohreallymedia\Recovery'
if ($NoInstall) { $recovery = $PSScriptRoot }

foreach ($key in 'user.name', 'user.email') {
    if (-not (git config --global $key)) {
        $value = Read-Host "Git $key for your commits"
        if ($value) { git config --global $key $value }
    }
}

if (-not $NoInstall) {
    Step 'Install and update everything else'
    # Missing items that need a person are listed at the end of the check; they do not stop the recovery.
    powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $recovery 'Check-Computer.ps1') -Install
    Update-Path
}

Step 'Restore memory, skills and settings'
if (Test-Path (Join-Path $Root 'BookIdeas-Public\.git')) {
    & (Join-Path $recovery 'Restore-Home.ps1') -HomeRepo (Join-Path $Root 'BookIdeas-Public') -ClaudeHome $ClaudeHome -ReposRoot $Root
}

$skill = Join-Path $ClaudeHome 'skills\recover-dark-factory'
New-Item -ItemType Directory -Force $skill | Out-Null
Copy-Item (Join-Path $recovery 'skill\SKILL.md') $skill -Force

if (-not $NoSchedule) {
    Step 'Start backing up this computer'
    pwsh -NoProfile -ExecutionPolicy Bypass -File (Join-Path $recovery 'Register-Backup.ps1')
}

Step 'Ready for Claude'
'Sign in when Claude asks, then type:  Recover the dark factory'
if (-not $NoLaunch) {
    Set-Location (Join-Path $Root 'ohreallymedia')
    claude
}

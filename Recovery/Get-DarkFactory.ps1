# Downloads every repository of the dark factory, and nothing else, into the Repos folder. With a GitHub account
# it installs the GitHub CLI, signs in and downloads with it; without one it uses plain git and needs no login.
# It starts nothing. GitHub wins: a copy that is already there is made to
# match GitHub, after its old changes are saved to Repos\_saved. Runs in Windows PowerShell 5.1.
param(
    [string]$Folder,
    # 'y' or 'n'; asked when left out.
    [string]$SignIn
)
$ErrorActionPreference = 'Continue'
[Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
$env:GIT_TERMINAL_PROMPT = '0'

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    if (-not (Get-Command winget -ErrorAction SilentlyContinue)) { 'Install Git from https://git-scm.com/downloads, then run this again.'; exit 1 }
    'Installing Git ...'
    winget install -e --id Git.Git --accept-package-agreements --accept-source-agreements
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + $env:Path
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) { 'Git did not install. Install it, then run this again.'; exit 1 }
}

while ($SignIn -notmatch '^[yn]') { $SignIn = "$(Read-Host 'Do you have a GitHub account to sign in with? [y/n]')".Trim() }
$useGh = $SignIn -match '^y'
if ($useGh) {
    if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
        'Installing the GitHub CLI ...'
        winget install -e --id GitHub.cli --accept-package-agreements --accept-source-agreements
        $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + $env:Path
        if (-not (Get-Command gh -ErrorAction SilentlyContinue)) { 'The GitHub CLI did not install. Install it from https://cli.github.com, then run this again.'; exit 1 }
    }
    gh auth status *> $null
    if ($LASTEXITCODE -ne 0) {
        $env:GIT_TERMINAL_PROMPT = '1'
        gh auth login --hostname github.com --git-protocol https --web
        if ($LASTEXITCODE -ne 0) { 'The GitHub sign-in did not finish. Run this again.'; exit 1 }
    }
    gh auth setup-git
}

$list = 'https://raw.githubusercontent.com/StewartScottRogers/ohreallymedia/main/site/messages/repositories.json'
try { $names = (Invoke-RestMethod -UseBasicParsing $list).PSObject.Properties.Name }
catch { "Could not read the list of repositories: $_"; exit 1 }

$common = Join-Path $PSScriptRoot 'Common.ps1'
if (-not $PSScriptRoot -or -not (Test-Path $common)) {
    $common = Join-Path $env:TEMP 'DarkFactory-Common.ps1'
    Invoke-WebRequest -UseBasicParsing https://raw.githubusercontent.com/StewartScottRogers/ohreallymedia/main/Recovery/Common.ps1 -OutFile $common -ErrorAction Stop
}
. $common
try {
    if (-not $Folder) { $Folder = Select-ReposFolder }
    Assert-NoSession $Folder
}
catch { "$_"; exit 1 }

New-Item -ItemType Directory -Force $Folder | Out-Null
$saved = Join-Path $Folder "_saved\$(Get-Date -Format yyyyMMdd-HHmmss)"
$failed = 0
$names = @($names) + 'BookIdeas-Public'   # the factory's notes
foreach ($name in $names) {
    if (-not (Sync-Checkout "https://github.com/StewartScottRogers/$name.git" (Join-Path $Folder $name) $saved -UseGh:$useGh)) { $failed++ }
}
''
"In $Folder. Each repository's README and LICENSE say what it is and what you may do with it."
if ($failed -eq 0 -and $useGh) {
    ''
    if ((Read-Host 'Do you want to sign in and set up this computer to run a factory? Enter for no [y/N]') -match '^\s*y') {
        powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $Folder 'ohreallymedia\Recovery\Recover.ps1') -Root $Folder
        exit $LASTEXITCODE
    }
}
exit [int]($failed -gt 0)

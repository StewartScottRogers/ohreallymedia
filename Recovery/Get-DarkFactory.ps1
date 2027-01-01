# Downloads every public repository of the dark factory into one folder. It only downloads: it starts nothing,
# changes no settings and needs no GitHub account. Run it again to bring the copies up to date.
# Runs in Windows PowerShell 5.1.
param([string]$Folder = (Join-Path $env:USERPROFILE 'dark-factory'))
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

$list = 'https://raw.githubusercontent.com/StewartScottRogers/ohreallymedia/main/site/messages/repositories.json'
try { $names = (Invoke-RestMethod -UseBasicParsing $list).PSObject.Properties.Name }
catch { "Could not read the list of repositories: $_"; exit 1 }

New-Item -ItemType Directory -Force $Folder | Out-Null
$failed = 0
foreach ($name in $names) {
    $dir = Join-Path $Folder $name
    if (Test-Path (Join-Path $dir '.git')) {
        git -C $dir pull --ff-only --quiet
        if ($LASTEXITCODE -eq 0) { "updated     $name" } else { "left as is  $name (it has changes of its own)" }
    }
    else {
        git -c core.longpaths=true clone --quiet "https://github.com/StewartScottRogers/$name.git" $dir
        if ($LASTEXITCODE -eq 0) { "downloaded  $name" } else { "FAILED      $name"; $failed++ }
    }
}
''
"In $Folder. Each repository's README and LICENSE say what it is and what you may do with it."
exit [int]($failed -gt 0)

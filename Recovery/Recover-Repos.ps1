# Gets every repository onto this computer and up to date. An old checkout's unsaved work is backed up first and
# is never overwritten: a checkout with changes is left where it is. Safe to run again.
param(
    [string]$Root = 'C:\repos',
    [string]$StateDir = (Join-Path $env:LOCALAPPDATA 'darkfactory'),
    [string]$ClaudeHome = (Join-Path $env:USERPROFILE '.claude'),
    [string]$Remote = 'https://github.com/StewartScottRogers',
    [string]$List = (Join-Path $PSScriptRoot '..\site\messages\repositories.json')
)
$ErrorActionPreference = 'Continue'
$names = (Get-Content $List -Raw | ConvertFrom-Json).PSObject.Properties.Name
New-Item -ItemType Directory -Force $Root | Out-Null
$failed = 0

if (Get-ChildItem $Root -Directory | Where-Object { Test-Path (Join-Path $_.FullName '.git') }) {
    'Backing up what the old checkouts hold ...'
    & "$PSScriptRoot\Backup.ps1" -Root $Root -StateDir $StateDir -ClaudeHome $ClaudeHome -HomeRepo (Join-Path $Root 'BookIdeas')
    & "$PSScriptRoot\Check-Backup.ps1" -StateDir $StateDir
}

foreach ($name in $names) {
    $dir = Join-Path $Root $name
    if (-not (Test-Path (Join-Path $dir '.git'))) {
        git clone --quiet "$Remote/$name.git" $dir
        if ($LASTEXITCODE -ne 0) { "FAILED   $name did not clone"; $failed++; continue }
        "cloned   $name"
        continue
    }
    git -C $dir fetch --quiet --prune origin
    if ($LASTEXITCODE -ne 0) { "FAILED   $name did not fetch"; $failed++; continue }
    git -C $dir pull --ff-only --quiet 2>$null
    if ($LASTEXITCODE -eq 0) { "updated  $name" }
    else { "LEFT     $name as it was (changes or a branch of its own); its work is in the backup" }
}
exit [int]($failed -gt 0)

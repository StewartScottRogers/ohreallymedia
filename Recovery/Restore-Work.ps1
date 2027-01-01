# Brings back the work the old computer had not published. Each backup that holds something no branch on GitHub
# has is put in <repository>.recovered\<folder>, on a branch recovered/<computer>/<folder>, for review.
# Nothing existing is changed. Safe to run again.
param(
    [string]$Root,
    [string]$StateDir = (Join-Path $env:LOCALAPPDATA 'darkfactory'),
    [string]$OldComputer,
    [string]$List = (Join-Path $PSScriptRoot '..\site\messages\repositories.json')
)
$ErrorActionPreference = 'Continue'
if (-not $Root) { $Root = Split-Path (Split-Path $PSScriptRoot) }
$names = @((Get-Content $List -Raw | ConvertFrom-Json).PSObject.Properties.Name) + 'BookIdeas-Public'
$idFile = Join-Path $StateDir 'computer-id'
. "$PSScriptRoot\Common.ps1"
$person = Get-Person $StateDir
$mine = if (Test-Path $idFile) { "$person.$((Get-Content $idFile -Raw).Trim())" }

$refs = foreach ($name in $names) {
    $dir = Join-Path $Root $name
    if (-not (Test-Path (Join-Path $dir '.git'))) { "FAILED   $name is not here; run Recover-Repos.ps1" | Write-Host; continue }
    git -C $dir fetch --quiet --force origin 'refs/backup/*:refs/backup/*'
    if ($LASTEXITCODE -ne 0) { "FAILED   could not fetch the backups of $name" | Write-Host; continue }
    foreach ($line in git -C $dir for-each-ref --format='%(refname) %(objectname) %(committerdate:unix)' refs/backup) {
        $ref, $sha, $when = $line -split ' '
        $parts = $ref -split '/'
        [pscustomobject]@{ repo = $name; dir = $dir; id = $parts[2]; folder = $parts[3]; sha = $sha; when = [long]$when }
    }
}

$others = @($refs | Where-Object { $_.id -ne $mine -and (Test-OwnBackup $_.id $person) } | Group-Object id |
    Sort-Object { ($_.Group | Measure-Object when -Maximum).Maximum } -Descending)
if (-not $others) { 'No backup from another computer was found.'; exit 1 }
foreach ($o in $others) {
    $last = [DateTimeOffset]::FromUnixTimeSeconds([long]($o.Group | Measure-Object when -Maximum).Maximum).LocalDateTime
    "computer $($o.Name): newest change $last"
}
if (-not $OldComputer) { $OldComputer = $others[0].Name }
"Restoring from computer $OldComputer."

$failed = 0
foreach ($b in $refs | Where-Object { $_.id -eq $OldComputer -and $_.folder -ne 'home' }) {
    if (git -C $b.dir for-each-ref --count=1 --contains $b.sha refs/remotes) { continue }
    $to = Join-Path (Join-Path $Root "$($b.repo).recovered") $b.folder
    if (Test-Path $to) { "kept     $to (already restored)"; continue }
    git -C $b.dir worktree add --quiet -b "recovered/$OldComputer/$($b.folder)" $to $b.sha
    if ($LASTEXITCODE -ne 0) { "FAILED   $($b.repo) $($b.folder)"; $failed++; continue }
    "restored $to : $(git -C $to log -1 --format=%s)"
}
exit [int]($failed -gt 0)

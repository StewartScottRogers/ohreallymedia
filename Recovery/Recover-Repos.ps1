# Gets every repository onto this computer, matching GitHub. An old checkout's changes are first backed up to
# GitHub and saved to Repos\_saved, then overwritten. Safe to run again.
param(
    [string]$Root,
    [string]$StateDir = (Join-Path $env:LOCALAPPDATA 'darkfactory'),
    [string]$ClaudeHome = (Join-Path $env:USERPROFILE '.claude'),
    [string]$Remote = 'https://github.com/StewartScottRogers',
    [string]$List = (Join-Path $PSScriptRoot '..\site\messages\repositories.json')
)
$ErrorActionPreference = 'Continue'
if (-not $Root) { $Root = Split-Path (Split-Path $PSScriptRoot) }
. "$PSScriptRoot\Common.ps1"
try { Assert-NoSession $Root } catch { "$_"; exit 1 }
$names = (Get-Content $List -Raw | ConvertFrom-Json).PSObject.Properties.Name
New-Item -ItemType Directory -Force $Root | Out-Null
$failed = 0

if (Get-ChildItem $Root -Directory | Where-Object { Test-Path (Join-Path $_.FullName '.git') }) {
    'Backing up what the old checkouts hold ...'
    & "$PSScriptRoot\Backup.ps1" -Root $Root -StateDir $StateDir -ClaudeHome $ClaudeHome -HomeRepo (Join-Path $Root 'BookIdeas-Public')
    & "$PSScriptRoot\Check-Backup.ps1" -StateDir $StateDir
}

$saved = Join-Path $Root "_saved\$(Get-Date -Format yyyyMMdd-HHmmss)"
$useGh = $false
if (Get-Command gh -ErrorAction SilentlyContinue) { gh auth status *> $null; $useGh = $LASTEXITCODE -eq 0 }
foreach ($name in $names) {
    if (-not (Sync-Checkout "$Remote/$name.git" (Join-Path $Root $name) $saved -UseGh:$useGh)) { $failed++ }
}
exit [int]($failed -gt 0)

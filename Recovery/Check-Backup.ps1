# Says whether the backup is healthy. Exits 1, with the reasons, when it needs attention.
param([string]$StateDir = (Join-Path $env:LOCALAPPDATA 'darkfactory'))
$file = Join-Path $StateDir 'backup-status.json'
if (-not (Test-Path $file)) { 'ALARM: no backup has finished on this computer.'; exit 1 }
$status = Get-Content $file -Raw | ConvertFrom-Json
$age = [int]((Get-Date).ToUniversalTime() - ([datetime]$status.finished).ToUniversalTime()).TotalMinutes
$problems = @($status.items | Where-Object state -in 'FAILED', 'left out')
if ($age -gt 120) { "ALARM: the last backup finished $age minutes ago." }
$problems | ForEach-Object { "$($_.state): $($_.name): $($_.detail)" }
if ($age -gt 120 -or $problems) { exit 1 }
"Backup healthy: finished $age minutes ago, $(@($status.items).Count) items."

# Stops the dark factory. Run it through Close-Factory.cmd or Panic-Stop.cmd.
#   Close: asks every session to save, commit and push; backs up; stops them only if all of that worked.
#   Panic: locks the screen first; backs up; stops every session; signs out of GitHub and Claude. Asks nothing.
# Nothing is ever erased.
param(
    [Parameter(Mandatory)][ValidateSet('Close', 'Panic')][string]$Mode,
    [string]$Backup = (Join-Path $PSScriptRoot 'Backup.ps1'),
    [string]$StateDir = (Join-Path $env:LOCALAPPDATA 'darkfactory'),
    [int]$WaitMinutes = 20,
    [int]$RetrySeconds = 30,
    [int]$Retries = 60,
    # How long a session gets to start on the request before its state is believed.
    [int]$SettleSeconds = 60
)
$ErrorActionPreference = 'Continue'
New-Item -ItemType Directory -Force $StateDir | Out-Null
$log = Join-Path $StateDir "$($Mode.ToLower()).log"
# Write-Host, so that what is said inside a function does not become part of what it returns.
function Say($text) { $line = "$(Get-Date -Format HH:mm:ss)  $text"; Write-Host $line; Add-Content $log $line }

function Get-Sessions {
    $json = herdr agent list 2>$null
    if ($LASTEXITCODE -ne 0 -or -not $json) { return @() }
    @(($json | Out-String | ConvertFrom-Json).result.agents)
}

# True when everything that can be saved is on GitHub. A file or commit refused as a secret stays refused however
# often it is tried, so it is reported and does not count against this.
function Save-Work {
    # The half-hourly run must not be working in the same folders.
    Stop-ScheduledTask -TaskName 'DarkFactory backup' -ErrorAction SilentlyContinue
    $file = Join-Path $StateDir 'backup-status.json'
    $started = (Get-Date).ToUniversalTime().AddSeconds(-2)
    & pwsh -NoProfile -ExecutionPolicy Bypass -File $Backup -StateDir $StateDir | Out-Null
    if (-not (Test-Path $file)) { Say 'Backup wrote no result.'; return $false }
    $status = Get-Content $file -Raw | ConvertFrom-Json
    if (([datetime]$status.finished).ToUniversalTime() -lt $started) { Say 'Backup did not finish.'; return $false }
    $status.items | Where-Object state -in 'FAILED', 'left out' | ForEach-Object { Say "  $($_.state): $($_.name): $($_.detail)" }
    -not @($status.items | Where-Object { $_.state -eq 'FAILED' -and $_.detail -notlike 'not pushed:*' })
}

$own = $env:HERDR_PANE_ID

if ($Mode -eq 'Panic') {
    rundll32 'user32.dll,LockWorkStation'
    Say 'PANIC STOP. Screen locked.'
    $saved = Save-Work
    for ($i = 1; -not $saved -and $i -le $Retries; $i++) {
        Say "Backup incomplete; trying again in $RetrySeconds seconds ($i of $Retries)."
        Start-Sleep -Seconds $RetrySeconds
        $saved = Save-Work
    }
    if ($saved) { Say 'Backup complete.' } else { Say 'Backup NOT complete. Staying signed in, so that it can still be run.' }
    # Every other session first: stopping the server would end this script too, if it runs inside herdr.
    Get-Sessions | Where-Object pane_id -ne $own | ForEach-Object { herdr pane close $_.pane_id 2>$null | Out-Null }
    Say 'Sessions stopped.'
    if ($saved) {
        gh auth logout --hostname github.com 2>&1 | ForEach-Object { Say "  $_" }
        $gh = $LASTEXITCODE
        claude auth logout 2>&1 | ForEach-Object { Say "  $_" }
        $cl = $LASTEXITCODE
        if ($gh -eq 0) { Say 'Signed out of GitHub.' } else { Say 'GitHub sign-out FAILED.' }
        if ($cl -eq 0) { Say 'Signed out of Claude.' } else { Say 'Claude sign-out FAILED.' }
        Say 'From another device, sign out all sessions as well.'
    }
    herdr server stop 2>$null | Out-Null
    exit [int](-not $saved)
}

Say 'Closing the factory.'
$message = 'Stewart is closing the factory (Close-Factory, run by Stewart). Finish or stop your current step safely, ' +
    'note in your task where you stopped, commit on a work branch and push it. Do not merge, release or start ' +
    'anything new. Then stop.'
$sessions = @(Get-Sessions | Where-Object pane_id -ne $own)
foreach ($s in $sessions) {
    herdr pane run $s.pane_id $message 2>$null | Out-Null
    Say "Asked $(Split-Path $s.cwd -Leaf) to save."
}
$deadline = (Get-Date).AddMinutes($WaitMinutes)
Start-Sleep -Seconds $SettleSeconds
$busy = @(Get-Sessions | Where-Object { $_.pane_id -ne $own -and $_.agent_status -notin 'idle', 'done' })
while ($busy -and (Get-Date) -lt $deadline) {
    Start-Sleep -Seconds ([Math]::Min(20, $RetrySeconds))
    $busy = @(Get-Sessions | Where-Object { $_.pane_id -ne $own -and $_.agent_status -notin 'idle', 'done' })
}
if ($busy) {
    $busy | ForEach-Object { Say "STILL BUSY or waiting for an answer: $(Split-Path $_.cwd -Leaf) ($($_.agent_status))" }
}
Say 'Backing up ...'
$saved = Save-Work
if ($busy -or -not $saved) {
    Say 'NOT CLOSED. The sessions are left running. Deal with what is listed above, then run Close-Factory again.'
    exit 1
}
Say 'Everything is saved. Stopping the sessions. It is safe to restart or shut down.'
$sessions | ForEach-Object { herdr pane close $_.pane_id 2>$null | Out-Null }
herdr server stop 2>$null | Out-Null
exit 0

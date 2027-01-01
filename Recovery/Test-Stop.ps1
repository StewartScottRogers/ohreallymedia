# Proves Stop-Factory.ps1 with pretend commands: nothing is locked, stopped or signed out. Exits 1 on failure.
$t = Join-Path ([IO.Path]::GetTempPath()) "stop-test-$([guid]::NewGuid().ToString('N'))"
New-Item -ItemType Directory "$t\bin" | Out-Null
$failures = 0
function Check($what, $ok) { if ($ok) { "pass  $what" } else { "FAIL  $what"; $script:failures++ } }

foreach ($name in 'gh', 'claude', 'rundll32') { Set-Content "$t\bin\$name.cmd" "@echo $name %*>>`"$t\calls`"" }
Set-Content "$t\bin\herdr.cmd" "@echo herdr %*>>`"$t\calls`"`r`n@if `"%1 %2`"==`"agent list`" type `"$t\agents.json`""
# The pretend backup succeeds or fails as the file 'result' says.
@"
param([string]`$StateDir)
Add-Content '$t\calls' 'backup'
`$r = (Get-Content '$t\result' -Raw).Trim()
`$items = @(@{ name = 'demo'; state = `$r.Split('|')[0]; detail = `$r.Split('|')[1] })
@{ finished = (Get-Date).ToUniversalTime().ToString('o'); items = `$items } | ConvertTo-Json -Depth 3 | Set-Content (Join-Path `$StateDir 'backup-status.json')
"@ | Set-Content "$t\backup.ps1"
function Set-Agents($status) {
    "{`"result`":{`"agents`":[{`"pane_id`":`"w9:p1`",`"cwd`":`"C:\\repos\\demo`",`"agent_status`":`"$status`"}]}}" | Set-Content "$t\agents.json"
}

$oldPath, $oldPane = $env:Path, $env:HERDR_PANE_ID
$env:Path = "$t\bin;$env:Path"; $env:HERDR_PANE_ID = $null
try {
    # Never run the real sign-out or lock from a test.
    foreach ($name in 'herdr', 'gh', 'claude', 'rundll32') {
        if ((& pwsh -NoProfile -Command "(Get-Command $name).Source") -notlike "$t\*") { throw "$name is not the pretend one" }
    }
    function Invoke-Stop($mode, $result, $status) {
        Remove-Item "$t\calls", "$t\state" -Recurse -Force -ErrorAction SilentlyContinue
        Set-Content "$t\result" $result; Set-Agents $status
        & pwsh -NoProfile -File "$PSScriptRoot\Stop-Factory.ps1" -Mode $mode -Backup "$t\backup.ps1" -StateDir "$t\state" -WaitMinutes 0 -RetrySeconds 1 -Retries 2 -SettleSeconds 0 | Out-Null
        $script:code = $LASTEXITCODE
        $script:calls = @(Get-Content "$t\calls" -ErrorAction SilentlyContinue | ForEach-Object { $_.Trim() })
        if ($env:STOPTEST_SHOW) { "--- $mode $result $status (exit $code)"; $script:calls | Out-Host }
    }
    function At($pattern) { for ($i = 0; $i -lt $calls.Count; $i++) { if ($calls[$i] -like $pattern) { return $i } } -1 }

    Invoke-Stop Panic 'ok|x' working
    Check 'panic locks before anything else' ((At 'rundll32*') -eq 0)
    Check 'panic backs up, then stops, then signs out' ((At 'backup') -lt (At 'herdr pane close*') -and (At 'herdr pane close*') -lt (At 'gh auth logout*'))
    Check 'panic signs out of both' ((At 'gh auth logout*') -ge 0 -and (At 'claude auth logout*') -ge 0 -and $code -eq 0)
    Invoke-Stop Panic 'FAILED|no network' working
    Check 'panic with no backup retries' (@($calls -eq 'backup').Count -eq 3)
    Check 'panic with no backup stops sessions but stays signed in' ((At 'herdr server stop') -ge 0 -and (At '*logout*') -eq -1 -and $code -eq 1)
    Invoke-Stop Panic 'FAILED|not pushed: key in commit' working
    Check 'a refused secret does not block the sign-out' ((At 'gh auth logout*') -ge 0)
    Invoke-Stop Close 'ok|x' idle
    Check 'close asks, backs up, then stops' ((At 'herdr pane run*') -lt (At 'backup') -and (At 'backup') -lt (At 'herdr server stop') -and $code -eq 0)
    Check 'close neither locks nor signs out' ((At 'rundll32*') -eq -1 -and (At '*logout*') -eq -1)
    Invoke-Stop Close 'ok|x' working
    Check 'close leaves a busy session running' ((At 'herdr server stop') -eq -1 -and $code -eq 1)
    Invoke-Stop Close 'FAILED|no network' idle
    Check 'close leaves everything running if the backup fails' ((At 'herdr server stop') -eq -1 -and $code -eq 1)
}
finally { $env:Path = $oldPath; $env:HERDR_PANE_ID = $oldPane; Remove-Item $t -Recurse -Force -ErrorAction SilentlyContinue }
"$failures failure(s)"
exit [int]($failures -gt 0)

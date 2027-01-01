# Proves Check-Computer.ps1 with pretend tools, so nothing is installed. Exits 1 if any check fails.
$t = Join-Path ([IO.Path]::GetTempPath()) "computer-test-$([guid]::NewGuid().ToString('N'))"
New-Item -ItemType Directory $t | Out-Null
$failures = 0
function Check($what, $ok) { if ($ok) { "pass  $what" } else { "FAIL  $what"; $script:failures++ } }

Set-Content "$t\old.txt" '1.0'
$q = $t -replace "'", "''"
$list = @(
    @{ name = 'absent'; for = 'test'; min = '1.0'; check = "Get-Content '$q\new.txt'"; install = "Set-Content '$q\new.txt' '1.0'; Add-Content '$q\log' i" }
    @{ name = 'stale'; for = 'test'; min = '2.0'; check = "Get-Content '$q\old.txt'"; install = 'throw "wrong command"'; update = "Set-Content '$q\old.txt' '2.1'; Add-Content '$q\log' u" }
    @{ name = 'by hand'; for = 'test'; min = '1.0'; check = "Get-Content '$q\never.txt'"; manual = 'sign in' }
)
ConvertTo-Json $list | Set-Content "$t\list.json"

foreach ($shell in 'powershell', 'pwsh') {
    if (-not (Get-Command $shell -ErrorAction SilentlyContinue)) { continue }
    Remove-Item "$t\new.txt", "$t\log" -ErrorAction SilentlyContinue
    Set-Content "$t\old.txt" '1.0'
    $run = { param($more) & $shell -NoProfile -ExecutionPolicy Bypass -File "$PSScriptRoot\Check-Computer.ps1" -List "$t\list.json" @more | Out-String }

    $out = & $run @()
    Check "$shell`: looking reports missing and old" ($out -match 'MISSING\s+absent' -and $out -match 'OLD\s+stale')
    Check "$shell`: looking changes nothing" (-not (Test-Path "$t\log"))
    $out = & $run @('-Install')
    Check "$shell`: installs the missing and updates the old" ($out -match 'ok\s+absent' -and $out -match 'ok\s+stale 2\.1')
    Check "$shell`: leaves the manual one, and says how" ($out -match 'sign in' -and $LASTEXITCODE -eq 1)
    $null = & $run @('-Install')
    Check "$shell`: a second run installs nothing" (@(Get-Content "$t\log").Count -eq 2)
}

Remove-Item $t -Recurse -Force -ErrorAction SilentlyContinue
"$failures failure(s)"
exit [int]($failures -gt 0)

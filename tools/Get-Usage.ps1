# What is left of the Claude plan, as the status line of any session last saw it. Exit 2 below 30%, 3 below 10%.
$file = Join-Path $env:LOCALAPPDATA 'darkfactory\usage.json'
if (-not (Test-Path $file)) { 'No reading yet: a session has to answer once first.'; exit 1 }
$u = Get-Content $file -Raw | ConvertFrom-Json
if ($null -eq $u.seven_day.used_percentage) { 'The last reading has no weekly figure.'; exit 1 }
$left = [math]::Round(100 - $u.seven_day.used_percentage)
$resets = [DateTimeOffset]::FromUnixTimeSeconds($u.seven_day.resets_at).LocalDateTime
$age = [int]((Get-Date) - (Get-Item $file).LastWriteTime).TotalMinutes
"Week: $left% left, resets $($resets.ToString('ddd yyyy-MM-dd HH:mm')) (read $age minutes ago)"
if ($left -lt 10) { exit 3 } elseif ($left -lt 30) { exit 2 }

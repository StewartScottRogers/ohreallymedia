# Runs Backup.ps1 every 30 minutes for the signed-in user, with no window. Safe to run again.
$ErrorActionPreference = 'Stop'
$pwsh = (Get-Command pwsh).Source
$action = New-ScheduledTaskAction -Execute 'conhost.exe' -Argument "--headless `"$pwsh`" -NoProfile -ExecutionPolicy Bypass -File `"$PSScriptRoot\Backup.ps1`""
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(30) -RepetitionInterval (New-TimeSpan -Minutes 30)
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 25) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName 'DarkFactory backup' -Action $action -Trigger $trigger -Settings $settings -Force | Out-Null
'Registered: DarkFactory backup, every 30 minutes.'

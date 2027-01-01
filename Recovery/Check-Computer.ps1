# Compares this computer with requirements.json. Without -Install it changes nothing.
# With -Install it installs what is missing and updates what is older than the minimum.
# Runs in Windows PowerShell 5.1, which is all a new computer has.
# Exit 0: everything is here. Exit 1: something is still missing or old.
param(
    [switch]$Install,
    [string]$List = (Join-Path $PSScriptRoot 'requirements.json')
)
$ErrorActionPreference = 'Continue'

function Update-Path {
    $paths = [Environment]::GetEnvironmentVariable('Path', 'Machine'), [Environment]::GetEnvironmentVariable('Path', 'User'), $env:Path
    $env:Path = (($paths -join ';') -split ';' | Where-Object { $_ } | Select-Object -Unique) -join ';'
}

# 'ok', 'missing' or 'old', with the version found.
function Get-State($item) {
    $global:LASTEXITCODE = 0
    try { $out = (Invoke-Expression $item.check 2>$null | Out-String) } catch { $out = '' }
    if ($LASTEXITCODE -ne 0 -or $out -notmatch '\d+(\.\d+)+') { return 'missing', '' }
    $found = $Matches[0]
    if ([version]$found -lt [version]$item.min) { return 'old', $found }
    return 'ok', $found
}

Update-Path
$left = 0
# Windows PowerShell passes a JSON array down the pipeline as one object, so assign it first.
$items = Get-Content $List -Raw | ConvertFrom-Json
foreach ($item in $items) {
    $state, $found = Get-State $item
    if ($state -ne 'ok') {
        $command = $item.install
        if ($state -eq 'old' -and $item.update) { $command = $item.update }
        if ($Install -and $command) {
            "installing  $($item.name) ..."
            try { Invoke-Expression $command | Out-Host } catch { "  $_" }
            Update-Path
            $state, $found = Get-State $item
        }
    }
    if ($state -eq 'ok') { "ok       $($item.name) $found"; continue }
    $left++
    $how = $item.manual
    if (-not $how) { $how = $command }
    $admin = ''
    if ($item.admin) { $admin = ' [needs administrator]' }
    "{0,-8} {1} {2} (needs {3}, for {4}){5}`n         {6}" -f $state.ToUpper(), $item.name, $found, $item.min, $item.for, $admin, $how
}
''
if ($left) { "$left to deal with."; exit 1 }
'Ready.'

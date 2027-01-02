param(
    [Parameter(Mandatory)]
    [ValidateSet('ohreallymedia', 'ScOWLy', 'ScOWL', 'Surly', 'Surl', 'Curl', 'Snippy', 'Snip', 'AgentJig.Claude', 'AgentJig.Herdr')]
    [string]$Repo,
    [int]$TimeoutSeconds = 600,
    [switch]$CheckOnly
)
$ErrorActionPreference = 'Stop'
# The Repos (or Repo) folder at the top of a drive, C: first.
$repos = Get-PSDrive -PSProvider FileSystem | Sort-Object { $_.Name -ne 'C' }, Name |
    ForEach-Object { "$($_.Root)Repos", "$($_.Root)Repo" } | Where-Object { Test-Path "$_\ohreallymedia" } | Select-Object -First 1
if (-not $repos) { throw 'No Repos folder holds ohreallymedia.' }
$dir = Join-Path $repos $Repo
$script = Join-Path $dir 'hrdrClaudeNative.cmd'
if (-not (Test-Path $script)) { throw "Missing $script" }

function Get-Panes {
    if (-not (Get-Command herdr -ErrorAction SilentlyContinue)) { return @() }
    $json = herdr pane list 2>$null
    if ($LASTEXITCODE -ne 0 -or -not $json) { return @() }
    @(($json | ConvertFrom-Json).result.panes | Where-Object { $_.cwd -and $_.cwd.TrimEnd('\') -eq $dir })
}

$before = @(Get-Panes)
$running = @($before | Where-Object { $_.agent -eq 'claude' })
if ($running) { "ALREADY RUNNING $Repo pane=$($running[0].pane_id)"; return }
if ($CheckOnly) { "NOT RUNNING $Repo"; return }

# A launching Claude session's variables must not reach the new session.
Get-ChildItem Env: | Where-Object Name -match '^(CLAUDE|HERDR)' | ForEach-Object { Remove-Item "Env:$($_.Name)" }
# Its own console window: the script attaches to herdr and needs a real terminal.
Start-Process cmd.exe -ArgumentList '/c', "`"$script`"" -WorkingDirectory $dir -WindowStyle Minimized

$deadline = (Get-Date).AddSeconds($TimeoutSeconds)
while ((Get-Date) -lt $deadline) {
    Start-Sleep -Seconds 3
    $new = @(Get-Panes | Where-Object { $_.pane_id -notin $before.pane_id })
    if ($new) { "STARTED $Repo pane=$($new[0].pane_id)"; return }
}
throw "No herdr pane for $Repo after $TimeoutSeconds seconds. Look at its minimised window."

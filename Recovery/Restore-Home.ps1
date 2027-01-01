# Puts back Claude's memory, skills and settings from the newest backup in BookIdeas-Public. Whatever it replaces is
# first copied to <ClaudeHome>\backups\before-recovery-<time>. Paths to the old computer's .claude folder are
# rewritten to this one's. Runs in Windows PowerShell 5.1.
param(
    [string]$HomeRepo,
    [string]$ClaudeHome = (Join-Path $env:USERPROFILE '.claude'),
    # Where the Repos folder is on this computer.
    [string]$ReposRoot,
    [string]$StateDir = (Join-Path $env:LOCALAPPDATA 'darkfactory')
)
$ErrorActionPreference = 'Stop'
if (-not $ReposRoot) { $ReposRoot = Split-Path (Split-Path $PSScriptRoot) }
if (-not $HomeRepo) { $HomeRepo = Join-Path $ReposRoot 'BookIdeas-Public' }
$ReposRoot = $ReposRoot.TrimEnd('\')
# Claude names a project's memory folder after its path, with everything but letters and digits as '-'.
$slug = $ReposRoot -replace '[^A-Za-z0-9]', '-'

git -C $HomeRepo fetch --quiet --force origin 'refs/backup/*:refs/backup/*'
if ($LASTEXITCODE -ne 0) { throw 'Could not fetch the backups.' }
. "$PSScriptRoot\Common.ps1"
$person = Get-Person $StateDir
$ref = git -C $HomeRepo for-each-ref --sort=-committerdate --format='%(refname)' 'refs/backup/*/home' |
    Where-Object { Test-OwnBackup ($_ -split '/')[2] $person } | Select-Object -First 1
if (-not $ref) { "There is no backup of memory and settings for $person, so nothing was restored."; return }
$when = git -C $HomeRepo log -1 --format=%cI $ref

$work = Join-Path ([IO.Path]::GetTempPath()) "restore-$([guid]::NewGuid().ToString('N'))"
New-Item -ItemType Directory $work | Out-Null
try {
    git -C $HomeRepo archive --format=zip -o "$work\home.zip" $ref
    if ($LASTEXITCODE -ne 0) { throw 'Could not read the backup.' }
    Expand-Archive "$work\home.zip" "$work\files"

    $old = Join-Path $ClaudeHome "backups\before-recovery-$(Get-Date -Format yyyyMMdd-HHmmss)"
    $new = $ClaudeHome.TrimEnd('\')
    $utf8 = New-Object Text.UTF8Encoding $false
    $count = 0
    foreach ($file in Get-ChildItem "$work\files" -Recurse -File -Force) {
        $relative = $file.FullName.Substring((Get-Item "$work\files").FullName.Length + 1)
        $relative = $relative -replace '^(projects\\)[A-Za-z]--Repos?(?=-|\\)', ('${1}' + $slug)
        $to = Join-Path $ClaudeHome $relative
        if (Test-Path $to) {
            $keep = Join-Path $old $relative
            New-Item -ItemType Directory -Force (Split-Path $keep) | Out-Null
            Copy-Item $to $keep -Force
        }
        New-Item -ItemType Directory -Force (Split-Path $to) | Out-Null
        $text = [IO.File]::ReadAllText($file.FullName)
        # Three spellings: C:\Users\x\.claude, the same with doubled backslashes (JSON), and with slashes.
        foreach ($sep in '\', '\\', '/') {
            $pattern = '[A-Za-z]:' + [regex]::Escape($sep) + 'Users' + [regex]::Escape($sep) + '[^\\/"'']+' + [regex]::Escape($sep) + '\.claude'
            $text = [regex]::Replace($text, $pattern, $new.Replace('\', $sep).Replace('$', '$$'))
        }
        foreach ($sep in '\', '\\', '/') {
            $pattern = '(?i)\b[A-Z]:' + [regex]::Escape($sep) + 'Repos?(?![A-Za-z0-9_])'
            $text = [regex]::Replace($text, $pattern, $ReposRoot.Replace('\', $sep).Replace('$', '$$'))
        }
        [IO.File]::WriteAllText($to, $text, $utf8)
        $count++
    }
    "Restored $count files of memory, skills and settings, as of $when."
    if (Test-Path $old) { "What they replaced is in $old" }
}
finally { Remove-Item $work -Recurse -Force -ErrorAction SilentlyContinue }

# Backs up work that is not on GitHub yet, without touching any checkout.
# Each checkout and worktree goes to refs/backup/<computer id>/<folder> in its own repository; stashes to
# .../<folder>-stash<N>. Claude's memory, skills and settings go to .../home in the ohreallymedia repository.
# Files that look like secrets, and files over the size limit, are left out and reported in the status file.
[CmdletBinding()]
param(
    [string]$Root,
    [string]$StateDir = (Join-Path $env:LOCALAPPDATA 'darkfactory'),
    [string]$ClaudeHome = (Join-Path $env:USERPROFILE '.claude'),
    [string]$HomeRepo,
    [long]$MaxBytes = 20MB
)
$ErrorActionPreference = 'Stop'
if (-not $Root) { $Root = Split-Path (Split-Path $PSScriptRoot) }
if (-not $HomeRepo) { $HomeRepo = Join-Path $Root 'ohreallymedia' }
$PSNativeCommandUseErrorActionPreference = $false
$env:GIT_TERMINAL_PROMPT = '0'
$env:GCM_INTERACTIVE = 'never'

New-Item -ItemType Directory -Force $StateDir | Out-Null
$idFile = Join-Path $StateDir 'computer-id'
if (-not (Test-Path $idFile)) { [guid]::NewGuid().ToString('N').Substring(0, 8) | Set-Content $idFile }
. "$PSScriptRoot\Common.ps1"
$id = "$(Get-Person $StateDir).$((Get-Content $idFile -Raw).Trim())"

$secretNames = '(^|/)(\.env(\..*)?|credentials\.json|\.credentials\.json|id_rsa|id_ed25519)$|\.(pfx|p12|pem|key|snk)$'
$secretText = 'BEGIN [A-Z ]*PRIVATE KEY|gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{60}|sk-ant-[A-Za-z0-9_\-]{20}|AKIA[0-9A-Z]{16}|xox[abpr]-[0-9A-Za-z\-]{20}|oy2[a-z0-9]{43}'

# Snapshots are pushed to public repositories, so they never carry the address git is set up with.
$env:GIT_AUTHOR_NAME = $env:GIT_COMMITTER_NAME = 'Dark factory backup'
$env:GIT_AUTHOR_EMAIL = $env:GIT_COMMITTER_EMAIL = "$($id.Split('.')[0])@users.noreply.github.com"

$items = [System.Collections.Generic.List[object]]::new()
$script:stagingHome = $false
function Add-Result($name, $state, $detail) { $items.Add([pscustomobject]@{ name = $name; state = $state; detail = $detail }) }

function Invoke-Git([string]$dir) {
    $out = & git -C $dir -c core.quotepath=false -c core.safecrlf=false @args 2>$null
    if ($LASTEXITCODE -ne 0) { throw "git $($args -join ' ') failed in $dir" }
    $out
}

# Why a file must not be published, or nothing when it may be.
# The notes, memory and settings are meant to be public, so personal email addresses are held back from them.
$personal = '[A-Za-z0-9._%+-]+@(?!users\.noreply\.github\.com|anthropic\.com|example\.)[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.(com|net|org|io|dev|me)\b'

function Get-Refusal($dir, $spec, $path) {
    if ($path -match $secretNames) { return 'secret file name' }
    $size = & git -C $dir cat-file -s $spec 2>$null
    if ($LASTEXITCODE -ne 0) { return $null }
    if ([long]$size -gt $MaxBytes) { return "larger than $MaxBytes bytes" }
    $text = & git -C $dir cat-file blob $spec 2>$null | Out-String
    if ($text -cmatch $secretText) { return 'looks like a secret' }
    $isNotes = $script:stagingHome -or ($dir -eq $HomeRepo -and $path -like 'Records/*')
    if ($isNotes -and $text -match $personal) { return 'has a personal email address' }
}

# Refusals in commits that no remote has: pushing them would publish them.
function Get-CommitRefusals($dir, $tip) {
    foreach ($commit in @(Invoke-Git $dir rev-list $tip --not --remotes)) {
        foreach ($path in @(Invoke-Git $dir diff-tree -r -m --root --no-commit-id --name-only --diff-filter=AMT $commit)) {
            $why = Get-Refusal $dir "${commit}:$path" $path
            if ($why) { "$path ($why) in commit $($commit.Substring(0,8))" }
        }
    }
}

function Push-Ref($dir, $sha, $ref) {
    Invoke-Git $dir push --quiet --force origin "${sha}:$ref" | Out-Null
}

# A commit of everything in the work tree, made with a scratch index so the real one is not touched.
function New-Snapshot($dir, $name, $parent, [string[]]$workTree) {
    $index = Join-Path $StateDir "index-$([guid]::NewGuid().ToString('N'))"
    try {
        $real = Join-Path (Invoke-Git $dir rev-parse --absolute-git-dir) 'index'
        if (-not $workTree -and (Test-Path $real)) { Copy-Item $real $index }
        $env:GIT_INDEX_FILE = $index
        if ($workTree) { Invoke-Git $dir @workTree add -A -f . | Out-Null } else { Invoke-Git $dir add -A | Out-Null }
        $base = if ($parent) { $parent } else { '4b825dc642cb6eb9a060e54bf8d69288fbee4904' }
        foreach ($path in @(Invoke-Git $dir diff --cached --name-only --no-renames --diff-filter=AMT $base)) {
            $why = Get-Refusal $dir ":$path" $path
            if (-not $why) { continue }
            Add-Result $name 'left out' "$path ($why)"
            if ($parent -and (& git -C $dir ls-tree $parent -- $path)) { Invoke-Git $dir reset --quiet $parent -- $path | Out-Null }
            else { Invoke-Git $dir update-index --force-remove -- $path | Out-Null }
        }
        Invoke-Git $dir write-tree
    }
    finally {
        Remove-Item Env:GIT_INDEX_FILE -ErrorAction SilentlyContinue
        Remove-Item $index -ErrorAction SilentlyContinue
    }
}

# A branch named audit, or in the repository's darkfactory.holdBranch setting, is never uploaded: not its
# worktree, its unpushed commits or anything built on them.
function Test-Held($dir, $tip) {
    $names = @('audit') + @(& git -C $dir config --get-all darkfactory.holdBranch)
    if ((& git -C $dir branch --show-current) -in $names) { return $true }
    foreach ($branch in $names) {
        & git -C $dir rev-parse --verify --quiet "refs/heads/$branch" | Out-Null
        if ($LASTEXITCODE -ne 0) { continue }
        $held = @(Invoke-Git $dir rev-list "refs/heads/$branch" --not --remotes)
        if (@(Invoke-Git $dir rev-list $tip --not --remotes | Where-Object { $_ -in $held })) { return $true }
    }
    $false
}

function Backup-Checkout($dir) {
    $name = (Split-Path $dir -Leaf) -replace '[^A-Za-z0-9_-]', '-'
    $ref = "refs/backup/$id/$name"
    try {
        $head = Invoke-Git $dir rev-parse HEAD
        if (Test-Held $dir $head) { Add-Result $name 'held' 'this branch is kept off GitHub'; return }
        $bad = @(Get-CommitRefusals $dir $head)
        if ($bad) { Add-Result $name 'FAILED' "not pushed: $($bad -join '; ')"; return }
        $tree = New-Snapshot $dir $name $head
        $sha = $head
        if ($tree -ne (Invoke-Git $dir rev-parse "$head^{tree}")) {
            $branch = & git -C $dir branch --show-current
            # Fixed dates give an unchanged snapshot the same id, so it is not pushed again.
            $env:GIT_AUTHOR_DATE = $env:GIT_COMMITTER_DATE = Invoke-Git $dir show -s --format=%cI $head
            try { $sha = Invoke-Git $dir commit-tree $tree -p $head -m "Backup of $name on branch $branch" }
            finally { Remove-Item Env:GIT_AUTHOR_DATE, Env:GIT_COMMITTER_DATE }
        }
        $there = "$(Invoke-Git $dir ls-remote origin $ref)" -split '\s' | Select-Object -First 1
        if ($there -ne $sha) { Push-Ref $dir $sha $ref }
        Add-Result $name 'ok' $sha
    }
    catch {
        # Temporary worktrees can vanish while the run is going.
        if (Test-Path (Join-Path $dir '.git')) { Add-Result $name 'FAILED' "$_" } else { Add-Result $name 'gone' $dir }
    }
}

function Backup-Stashes($dir) {
    $name = (Split-Path $dir -Leaf) -replace '[^A-Za-z0-9_-]', '-'
    $n = 0
    foreach ($stash in @(& git -C $dir stash list --format=%H)) {
        try {
            if (Test-Held $dir $stash) { Add-Result "$name-stash$n" 'held' 'made on a branch kept off GitHub'; $n++; continue }
            $bad = @(Get-CommitRefusals $dir $stash)
            if ($bad) { Add-Result "$name-stash$n" 'FAILED' "not pushed: $($bad -join '; ')" }
            else { Push-Ref $dir $stash "refs/backup/$id/$name-stash$n"; Add-Result "$name-stash$n" 'ok' $stash }
        }
        catch { Add-Result "$name-stash$n" 'FAILED' "$_" }
        $n++
    }
}

function Backup-Home {
    if (-not (Test-Path (Join-Path $HomeRepo '.git'))) { Add-Result 'home' 'FAILED' "no checkout at $HomeRepo"; return }
    $stage = Join-Path $StateDir 'home'
    try {
        if (Test-Path $stage) { Remove-Item $stage -Recurse -Force }
        New-Item -ItemType Directory -Force $stage | Out-Null
        $want = @('settings.json', 'statusline.js', 'tokens.js', 'hooks', 'skills\dark-factory', 'skills\recover-dark-factory')
        $want += Get-ChildItem (Join-Path $ClaudeHome 'projects') -Directory -ErrorAction SilentlyContinue |
            Where-Object { Test-Path (Join-Path $_.FullName 'memory') } | ForEach-Object { "projects\$($_.Name)\memory" }
        foreach ($item in $want) {
            $from = Join-Path $ClaudeHome $item
            if (-not (Test-Path $from)) { continue }
            $to = Join-Path $stage $item
            New-Item -ItemType Directory -Force (Split-Path $to) | Out-Null
            Copy-Item $from $to -Recurse -Force
        }
        $script:stagingHome = $true
        try { $tree = New-Snapshot $HomeRepo 'home' $null @("--work-tree=$stage") }
        finally { $script:stagingHome = $false }
        $ref = "refs/backup/$id/home"
        $there = "$(Invoke-Git $HomeRepo ls-remote origin $ref)" -split '\s' | Select-Object -First 1
        $thereTree = if ($there) { & git -C $HomeRepo rev-parse "$there^{tree}" 2>$null }
        if ($thereTree -ne $tree) {
            $there = Invoke-Git $HomeRepo commit-tree $tree -m 'Claude memory, skills and settings'
            Push-Ref $HomeRepo $there $ref
        }
        Add-Result 'home' 'ok' $there
    }
    catch { Add-Result 'home' 'FAILED' "$_" }
}

foreach ($repo in Get-ChildItem $Root -Directory | Where-Object { Test-Path (Join-Path $_.FullName '.git') -PathType Container }) {
    try {
        $trees = @(Invoke-Git $repo.FullName worktree list --porcelain) -match '^worktree ' -replace '^worktree ', ''
        foreach ($dir in $trees) { if (Test-Path $dir) { Backup-Checkout ([IO.Path]::GetFullPath($dir)) } }
        Backup-Stashes $repo.FullName
    }
    catch { Add-Result $repo.Name 'FAILED' "$_" }
}
Backup-Home

$failed = @($items | Where-Object state -eq 'FAILED').Count
$status = [ordered]@{ computer = $id; finished = (Get-Date).ToUniversalTime().ToString('o'); failed = $failed; items = $items }
$status | ConvertTo-Json -Depth 4 | Set-Content (Join-Path $StateDir 'backup-status.json')
exit [int]($failed -gt 0)

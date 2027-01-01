# Shared by the recovery and the public download: where the Repos folder is, and how a checkout is made to match
# GitHub without losing anything. Runs in Windows PowerShell 5.1.

# Permanently installed, Windows-formatted drives: no USB, card, CD or network drives.
function Get-PermanentDrive {
    foreach ($disk in Get-CimInstance Win32_LogicalDisk -Filter 'DriveType=3') {
        if ($disk.FileSystem -notin 'NTFS', 'ReFS') { continue }
        $physical = Get-CimAssociatedInstance $disk -ResultClassName Win32_DiskPartition -ErrorAction SilentlyContinue |
            ForEach-Object { Get-CimAssociatedInstance $_ -ResultClassName Win32_DiskDrive -ErrorAction SilentlyContinue }
        if ($physical | Where-Object { $_.InterfaceType -eq 'USB' -or $_.MediaType -like 'Removable*' }) { continue }
        [pscustomobject]@{ Root = "$($disk.DeviceID)\"; FreeGB = [math]::Floor($disk.FreeSpace / 1GB) }
    }
}

function Test-CanWrite($root) {
    $probe = Join-Path $root "probe-$([guid]::NewGuid().ToString('N'))"
    try { New-Item -ItemType Directory $probe -ErrorAction Stop | Out-Null; Remove-Item $probe; $true } catch { $false }
}

# C: first, then the next letter.
function Get-DriveOrder($drives) { @($drives | Sort-Object { $_.Root -notlike 'C:*' }, Root) }

# An existing Repos or Repo folder at the top of a drive, or nothing.
function Find-ReposFolder($drives = (Get-PermanentDrive)) {
    foreach ($drive in Get-DriveOrder $drives) {
        foreach ($name in 'Repos', 'Repo') {
            $found = Get-ChildItem -LiteralPath $drive.Root -Directory -Force -ErrorAction SilentlyContinue |
                Where-Object Name -eq $name | Select-Object -First 1
            if ($found) { return $found.FullName }
        }
    }
}

# The existing folder; else Repos on the only suitable drive; else the one chosen from a numbered list.
function Select-ReposFolder($drives = (Get-PermanentDrive), [int]$MinimumGB = 20, [scriptblock]$Ask = { Read-Host $args[0] }) {
    $existing = Find-ReposFolder $drives
    if ($existing) { return $existing }
    $suitable = @(Get-DriveOrder $drives | Where-Object { $_.FreeGB -ge $MinimumGB -and (Test-CanWrite $_.Root) })
    if (-not $suitable) { throw "No permanent drive has $MinimumGB GB free." }
    $pick = 0
    if ($suitable.Count -gt 1) {
        Write-Host 'Where should the Repos folder go?'
        for ($i = 0; $i -lt $suitable.Count; $i++) {
            $mark = ''
            if ($i -eq 0) { $mark = '   [default]' }
            Write-Host ("  {0}. {1}  ({2} GB free){3}" -f ($i + 1), $suitable[$i].Root.TrimEnd('\'), $suitable[$i].FreeGB, $mark)
        }
        while ($true) {
            $answer = "$(& $Ask 'Number, or Enter for 1')".Trim()
            if (-not $answer) { break }
            $number = 0
            if ([int]::TryParse($answer, [ref]$number) -and $number -ge 1 -and $number -le $suitable.Count) { $pick = $number - 1; break }
            Write-Host "Type a number from 1 to $($suitable.Count)."
        }
    }
    $folder = Join-Path $suitable[$pick].Root 'Repos'
    New-Item -ItemType Directory -Force $folder | Out-Null
    $folder
}

# Refuses to overwrite checkouts that a running Claude session is working in.
function Assert-NoSession($folder) {
    if (-not (Get-Command herdr -ErrorAction SilentlyContinue)) { return }
    $json = herdr agent list 2>$null | Out-String
    if ($LASTEXITCODE -ne 0 -or -not $json.Trim()) { return }
    $busy = @(($json | ConvertFrom-Json).result.agents | Where-Object { $_.cwd -and $_.cwd.StartsWith("$folder\", 'OrdinalIgnoreCase') })
    if ($busy) { throw "Claude sessions are running in $folder. Close them first (Recovery\Close-Factory.cmd), then run this again." }
}

# Copies everything in a checkout that GitHub does not have into $to. Throws unless all of it was saved.
function Save-LocalWork($dir, $to) {
    $changed = @(git -C $dir -c core.quotepath=false diff --name-only --no-renames HEAD 2>$null)
    if ($LASTEXITCODE -ne 0) { throw 'could not list the changes' }
    $new = @(git -C $dir -c core.quotepath=false ls-files --others --exclude-standard)
    if ($LASTEXITCODE -ne 0) { throw 'could not list the new files' }
    $temporary = @()
    $n = 0
    foreach ($stash in @(git -C $dir stash list --format=%H)) {
        git -C $dir update-ref "refs/saved/stash$n" $stash
        $temporary += "refs/saved/stash$n"; $n++
    }
    try {
        $refs = @('HEAD', '--branches') + $temporary
        $unpushed = @(git -C $dir rev-list @refs --not --remotes)
        if (-not ($changed -or $new -or $unpushed)) { return $false }
        New-Item -ItemType Directory -Force (Join-Path $to 'files') -ErrorAction Stop | Out-Null
        foreach ($path in @($changed) + @($new)) {
            $from = Join-Path $dir $path
            if (-not (Test-Path -LiteralPath $from -PathType Leaf)) { Add-Content (Join-Path $to 'deleted.txt') $path; continue }
            $target = Join-Path (Join-Path $to 'files') $path
            New-Item -ItemType Directory -Force (Split-Path $target) -ErrorAction Stop | Out-Null
            Copy-Item -LiteralPath $from $target -Force -ErrorAction Stop
        }
        if ($unpushed) {
            git -C $dir bundle create (Join-Path $to 'commits.bundle') @refs --not --remotes 2>$null
            if ($LASTEXITCODE -ne 0) { throw 'could not save the unpushed commits' }
        }
        git -C $dir status --branch --short | Set-Content (Join-Path $to 'status.txt')
        $true
    }
    finally { foreach ($ref in $temporary) { git -C $dir update-ref -d $ref } }
}

# Makes one checkout match GitHub's main branch. Old changes are saved first; if that fails, nothing is touched.
# Files GitHub does not have stay where they are, and so do other branches. With -UseGh, which needs a signed-in
# GitHub CLI, a missing repository is downloaded with it; without, plain git needs no account.
function Sync-Checkout($url, $dir, $savedRoot, [switch]$UseGh) {
    $name = Split-Path $dir -Leaf
    if (-not (Test-Path (Join-Path $dir '.git'))) {
        if ($UseGh -and $url -match '^https://github\.com/(.+?)(\.git)?$') { gh repo clone $Matches[1] $dir -- --quiet -c core.longpaths=true }
        else { git -c core.longpaths=true clone --quiet $url $dir }
        if ($LASTEXITCODE -ne 0) { Write-Host "FAILED      $name did not download"; return $false }
        Write-Host "downloaded  $name"; return $true
    }
    try {
        git -C $dir fetch --quiet --prune origin
        if ($LASTEXITCODE -ne 0) { throw 'could not fetch' }
        git -C $dir remote set-head origin --auto 2>$null | Out-Null
        $main = git -C $dir symbolic-ref --short refs/remotes/origin/HEAD
        if ($LASTEXITCODE -ne 0) { throw 'GitHub names no main branch' }
        $branch = $main -replace '^origin/', ''
        $to = Join-Path $savedRoot $name
        $saved = Save-LocalWork $dir $to
        git -C $dir merge --abort 2>$null
        git -C $dir rebase --abort 2>$null
        git -C $dir checkout --quiet --force -B $branch $main
        if ($LASTEXITCODE -ne 0) { throw "could not switch to $branch" }
        $note = ''
        if ($saved) { $note = "   (old changes saved in $to)" }
        Write-Host "updated     $name$note"; $true
    }
    catch { Write-Host "FAILED      $name was left as it was: $_"; $false }
}

# Who is using this computer: the GitHub account, remembered in $stateDir. Backups are labelled with it, so that
# one person's recovery never picks up another's work or settings.
function Get-Person($stateDir) {
    $file = Join-Path $stateDir 'person'
    if (Test-Path $file) { return (Get-Content $file -Raw).Trim() }
    $login = $null
    if (Get-Command gh -ErrorAction SilentlyContinue) { $login = "$(gh api user -q .login 2>$null)".Trim() }
    if (-not $login) { return 'unknown' }
    New-Item -ItemType Directory -Force $stateDir | Out-Null
    Set-Content $file $login
    $login
}

# A backup label is <person>.<computer>. Labels from before this have no person and are the owner's.
function Test-OwnBackup($label, $person) {
    if ($label.Contains('.')) { return $label.StartsWith("$person.", 'OrdinalIgnoreCase') }
    $person -eq 'StewartScottRogers'
}

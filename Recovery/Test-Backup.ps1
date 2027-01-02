# Proves Backup.ps1 on throwaway repositories. Exits 1 if any check fails.
$ErrorActionPreference = 'Stop'
$t = Join-Path ([IO.Path]::GetTempPath()) "backup-test-$([guid]::NewGuid().ToString('N'))"
$failures = 0
function Check($what, $ok) { if ($ok) { "pass  $what" } else { "FAIL  $what"; $script:failures++ } }
function New-Repo($path, $bare) {
    git init --quiet --bare $bare; git clone --quiet $bare $path 2>$null
    git -C $path config user.name test; git -C $path config user.email test@example.invalid
    git -C $path config core.autocrlf false
}

New-Item -ItemType Directory "$t\repos", "$t\claude\projects\p\memory", "$t\remotes" | Out-Null
$work = "$t\repos\demo"
New-Repo $work "$t\remotes\demo.git"
Set-Content "$work\a.txt" 'one'; git -C $work add -A; git -C $work commit --quiet -m first; git -C $work push --quiet origin HEAD 2>$null
New-Repo "$t\home" "$t\remotes\home.git"
Set-Content "$t\claude\projects\p\memory\m.md" 'remembered'

Set-Content "$work\b.txt" 'unpushed commit'; git -C $work add -A; git -C $work commit --quiet -m second
Set-Content "$work\a.txt" 'stashed'; git -C $work stash --quiet
Set-Content "$work\a.txt" 'uncommitted'
Set-Content "$work\new.txt" 'untracked'
# Built here so that this file does not itself look like a secret.
Set-Content "$work\leak.txt" ('ghp_' + ('x' * 36))
Set-Content "$work\.env" 'A=1'
$before = git -C $work status --porcelain | Out-String

& "$PSScriptRoot\Backup.ps1" -Root "$t\repos" -StateDir "$t\state" -ClaudeHome "$t\claude" -HomeRepo "$t\home"
$code = $LASTEXITCODE
$status = Get-Content "$t\state\backup-status.json" -Raw | ConvertFrom-Json
$id = $status.computer

git clone --quiet "$t\remotes\demo.git" "$t\restored" 2>$null
git -C "$t\restored" fetch --quiet origin 'refs/backup/*:refs/backup/*'
$ref = "refs/backup/$id/demo"
Check 'run succeeds' ($code -eq 0)
Check 'uncommitted change comes back' ((git -C "$t\restored" show "${ref}:a.txt") -eq 'uncommitted')
Check 'untracked file comes back' ((git -C "$t\restored" show "${ref}:new.txt") -eq 'untracked')
Check 'unpushed commit comes back' ((git -C "$t\restored" log --format=%s $ref) -contains 'second')
Check 'stash comes back' ((git -C "$t\restored" show "refs/backup/$id/demo-stash0:a.txt") -eq 'stashed')
$files = git -C "$t\restored" ls-tree -r --name-only $ref
Check 'fake key is not pushed' ($files -notcontains 'leak.txt')
Check '.env is not pushed' ($files -notcontains '.env')
Check 'both are reported' (@($status.items | Where-Object state -eq 'left out').Count -eq 2)
Check 'checkout is unchanged' ((git -C $work status --porcelain | Out-String) -eq $before)
git -C "$t\home" fetch --quiet origin "refs/backup/$id/home"
Check 'memory comes back' ((git -C "$t\home" show "FETCH_HEAD:projects/p/memory/m.md") -eq 'remembered')

# A secret already committed must stop that checkout from being pushed at all.
git -C $work add leak.txt; git -C $work commit --quiet -m leak
& "$PSScriptRoot\Backup.ps1" -Root "$t\repos" -StateDir "$t\state" -ClaudeHome "$t\claude" -HomeRepo "$t\home"
Check 'committed secret fails the run' ($LASTEXITCODE -eq 1)
git -C "$t\restored" fetch --quiet --force origin 'refs/backup/*:refs/backup/*'
Check 'committed secret is not pushed' ((git -C "$t\restored" ls-tree -r --name-only $ref) -notcontains 'leak.txt')

# The repository that holds the memory also holds the notes, in Records: an address is held back from the notes only.
$site = "$t\repos\publisher"
New-Repo $site "$t\remotes\publisher.git"
Set-Content "$site\a.txt" 'one'; git -C $site add -A; git -C $site commit --quiet -m first; git -C $site push --quiet origin HEAD 2>$null
New-Item -ItemType Directory "$site\Records" | Out-Null
Set-Content "$site\Records\note.md" 'someone@somewhere.com'
Set-Content "$site\page.md" 'someone@somewhere.com'
& "$PSScriptRoot\Backup.ps1" -Root "$t\repos" -StateDir "$t\state" -ClaudeHome "$t\claude" -HomeRepo $site
git -C "$t\restored" remote set-url origin "$t\remotes\publisher.git"
git -C "$t\restored" fetch --quiet --force origin 'refs/backup/*:refs/backup/*'
$kept = git -C "$t\restored" ls-tree -r --name-only "refs/backup/$id/publisher"
Check 'an address in the notes is held back' (($kept -contains 'page.md') -and ($kept -notcontains 'Records/note.md'))

# A held branch stays off the remote: its own worktree, a branch built on it and a stash made there.
$held = "$t\repos\kept"
New-Repo $held "$t\remotes\kept.git"
Set-Content "$held\a.txt" 'one'; git -C $held add -A; git -C $held commit --quiet -m first; git -C $held push --quiet origin HEAD 2>$null
git -C $held worktree add --quiet "$t\repos\kept.private" -b private 2>$null
Set-Content "$t\repos\kept.private\p.txt" 'private'; git -C "$t\repos\kept.private" add -A; git -C "$t\repos\kept.private" commit --quiet -m private
Set-Content "$t\repos\kept.private\a.txt" 'private stash'; git -C "$t\repos\kept.private" stash --quiet
git -C $held worktree add --quiet "$t\repos\kept.child" -b child private 2>$null
git -C $held config darkfactory.holdBranch private
git -C $held worktree add --quiet "$t\repos\kept.audit" -b audit 2>$null
Set-Content "$t\repos\kept.audit\finding.txt" 'not yet fixed'
& "$PSScriptRoot\Backup.ps1" -Root "$t\repos" -StateDir "$t\state" -ClaudeHome "$t\claude" -HomeRepo $site
$refs = git -C "$t\remotes\kept.git" for-each-ref --format='%(refname)' refs/backup
Check 'the rest of that repository is backed up' (@($refs -match '/kept$').Count -eq 1)
Check 'a held branch and an audit worktree are not pushed' (-not ($refs -match 'private|child|stash|audit'))

Remove-Item $t -Recurse -Force -ErrorAction SilentlyContinue
"$failures failure(s)"
exit [int]($failures -gt 0)

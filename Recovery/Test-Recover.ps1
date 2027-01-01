# Rehearses a lost computer on throwaway repositories. Exits 1 if any check fails.
$t = Join-Path ([IO.Path]::GetTempPath()) "recover-test-$([guid]::NewGuid().ToString('N'))"
$failures = 0
function Check($what, $ok) { if ($ok) { "pass  $what" } else { "FAIL  $what"; $script:failures++ } }

New-Item -ItemType Directory "$t\remotes", "$t\old", "$t\claude" | Out-Null
'{ "demo": null, "other": "demo" }' | Set-Content "$t\list.json"
foreach ($name in 'demo', 'other', 'BookIdeas-Public') {
    git init --quiet --bare "$t\remotes\$name.git"
    git clone --quiet "$t\remotes\$name.git" "$t\old\$name" 2>$null
    git -C "$t\old\$name" config user.name test; git -C "$t\old\$name" config user.email test@example.invalid
    git -C "$t\old\$name" config core.autocrlf false
    Set-Content "$t\old\$name\a.txt" 'one'; git -C "$t\old\$name" add -A; git -C "$t\old\$name" commit --quiet -m first
    git -C "$t\old\$name" push --quiet origin HEAD 2>$null
}
$work = "$t\old\demo"
Set-Content "$work\b.txt" 'unpushed'; git -C $work add -A; git -C $work commit --quiet -m second
Set-Content "$work\a.txt" 'uncommitted'
& "$PSScriptRoot\Backup.ps1" -Root "$t\old" -StateDir "$t\state-old" -ClaudeHome "$t\claude" -HomeRepo "$t\old\BookIdeas-Public"
Remove-Item "$t\old" -Recurse -Force    # the computer is lost

$common = @{ Root = "$t\new"; StateDir = "$t\state-new"; List = "$t\list.json" }
git clone --quiet "$t\remotes\BookIdeas-Public.git" "$t\new\BookIdeas-Public" 2>$null
& "$PSScriptRoot\Recover-Repos.ps1" @common -ClaudeHome "$t\claude" -Remote "$t\remotes"
Check 'repositories arrive' ((Test-Path "$t\new\demo\a.txt") -and (Test-Path "$t\new\other\a.txt"))
& "$PSScriptRoot\Restore-Work.ps1" @common
$back = "$t\new\demo.recovered\demo"
Check 'uncommitted change comes back' ((Get-Content "$back\a.txt" -ErrorAction SilentlyContinue) -eq 'uncommitted')
Check 'unpushed commit comes back' ((git -C $back log --format=%s) -contains 'second')
Check 'published work is not duplicated' (-not (Test-Path "$t\new\other.recovered"))
Check 'the main checkout is untouched' ((Get-Content "$t\new\demo\a.txt") -eq 'one')
Set-Content "$back\a.txt" 'edited since'
& "$PSScriptRoot\Restore-Work.ps1" @common
Check 'running again overwrites nothing' ((Get-Content "$back\a.txt") -eq 'edited since')

# An out-of-date computer: GitHub wins, and its own unsaved work must be saved first.
Set-Content "$t\new\other\a.txt" 'old leftovers'
& "$PSScriptRoot\Recover-Repos.ps1" @common -ClaudeHome "$t\claude" -Remote "$t\remotes"
. "$PSScriptRoot\Common.ps1"
$id = "$(Get-Person "$t\state-new").$((Get-Content "$t\state-new\computer-id").Trim())"
Check 'the checkout matches GitHub again' ((Get-Content "$t\new\other\a.txt") -eq 'one')
Check 'leftover work is saved beside it' ((Get-Content "$t\new\_saved\*\other\files\a.txt") -eq 'old leftovers')
Check 'leftover work is backed up' ((git -C "$t\remotes\other.git" show "refs/backup/$id/other:a.txt") -eq 'old leftovers')

# Another person's backup is never picked up.
Check 'a snapshot never carries a personal address' ((git -C "$t\remotes\demo.git" for-each-ref --format='%(refname)' refs/backup | ForEach-Object { git -C "$t\remotes\demo.git" log -1 --format='%an' $_ }) -contains 'Dark factory backup')
Check 'own and older backups are mine' ((Test-OwnBackup 'StewartScottRogers.ab' 'StewartScottRogers') -and (Test-OwnBackup '1c7c164a' 'StewartScottRogers'))
Check 'a colleague''s backup is not mine' (-not (Test-OwnBackup 'helper.cd' 'StewartScottRogers') -and -not (Test-OwnBackup '1c7c164a' 'helper'))
Set-Content "$t\claude\settings.json" '{"who":"someone@somewhere.com"}'
& "$PSScriptRoot\Backup.ps1" -Root "$t\new" -StateDir "$t\state-new" -ClaudeHome "$t\claude" -HomeRepo "$t\new\BookIdeas-Public"
Check 'an email address is held out of the memory backup' ((git -C "$t\remotes\BookIdeas-Public.git" ls-tree -r --name-only "refs/backup/$id/home") -notcontains 'settings.json')

Remove-Item $t -Recurse -Force -ErrorAction SilentlyContinue
"$failures failure(s)"
exit [int]($failures -gt 0)

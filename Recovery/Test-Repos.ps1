# Proves the folder choice and "save, then overwrite" on throwaway folders. Exits 1 if any check fails.
$t = Join-Path ([IO.Path]::GetTempPath()) "repos-test-$([guid]::NewGuid().ToString('N'))"
$failures = 0
function Check($what, $ok) { if ($ok) { "pass  $what" } else { "FAIL  $what"; $script:failures++ } }
. "$PSScriptRoot\Common.ps1"

# Pretend drives are folders.
function Drive($name, $free) { New-Item -ItemType Directory -Force "$t\$name" | Out-Null; [pscustomobject]@{ Root = "$t\$name\"; FreeGB = $free } }
$script:asked = 0
$pick = { $script:asked++; '2' }
$enter = { $script:asked++; '' }

$one = Drive one 100
Check 'one drive: Repos is made, no question' ((Select-ReposFolder @($one) -Ask $pick) -eq "$t\one\Repos" -and $asked -eq 0)
$a = Drive a 100; $b = Drive b 100; $small = Drive small 5
Check 'several drives: Enter takes the first' ((Select-ReposFolder @($a, $b) -Ask $enter) -eq "$t\a\Repos" -and $asked -eq 1)
Remove-Item "$t\a\Repos"
Check 'several drives: a number is obeyed' ((Select-ReposFolder @($a, $b) -Ask $pick) -eq "$t\b\Repos")
$before = $asked
Check 'an existing Repos is used without asking' ((Select-ReposFolder @($a, $b) -Ask $enter) -eq "$t\b\Repos" -and $asked -eq $before)
New-Item -ItemType Directory "$t\small\repo" | Out-Null
Check 'an existing Repo counts, even on a full drive' ((Select-ReposFolder @($small) -Ask $enter) -eq "$t\small\repo")
Remove-Item "$t\b\Repos"; Remove-Item "$t\small\repo"
Check 'a drive with too little room is not offered' ((Select-ReposFolder @($small, $b) -Ask $enter) -eq "$t\b\Repos" -and $asked -eq $before)
Check 'no drive with room is an error' ($(try { Select-ReposFolder @($small) | Out-Null; $false } catch { $true }))

# Save, then overwrite.
git init --quiet --bare "$t\remote.git"
git clone --quiet "$t\remote.git" "$t\seed" 2>$null
function Set-Who($d) { git -C $d config user.name test; git -C $d config user.email test@example.invalid; git -C $d config core.autocrlf false }
Set-Who "$t\seed"
Set-Content "$t\seed\a.txt" 'one'; git -C "$t\seed" add -A; git -C "$t\seed" commit --quiet -m first; git -C "$t\seed" push --quiet origin HEAD 2>$null
$dir = "$t\work\demo"
$ok = Sync-Checkout "$t\remote.git" $dir "$t\saved0"
Check 'a missing repository is downloaded' ($ok -and (Get-Content "$dir\a.txt") -eq 'one')
Set-Who $dir
Set-Content "$dir\c.txt" 'local commit'; git -C $dir add -A; git -C $dir commit --quiet -m local
Set-Content "$dir\a.txt" 'stashed'; git -C $dir stash --quiet
Set-Content "$dir\a.txt" 'uncommitted'
Set-Content "$dir\notes.txt" 'only here'
Set-Content "$t\seed\a.txt" 'newer'; git -C "$t\seed" commit --quiet -am second; git -C "$t\seed" push --quiet origin HEAD 2>$null

$ok = Sync-Checkout "$t\remote.git" $dir "$t\saved"
Check 'the checkout matches GitHub' ($ok -and (Get-Content "$dir\a.txt") -eq 'newer' -and -not (git -C $dir log --format=%s | Select-String local))
Check 'a file GitHub does not have stays' ((Get-Content "$dir\notes.txt") -eq 'only here')
Check 'the uncommitted change was saved' ((Get-Content "$t\saved\demo\files\a.txt") -eq 'uncommitted')
git clone --quiet "$t\remote.git" "$t\back" 2>$null
git -C "$t\back" fetch --quiet "$t\saved\demo\commits.bundle" '+refs/*:refs/old/*'
Check 'the unpushed commit can be got back' (@(git -C "$t\back" log --all --format=%s) -contains 'local')
Check 'the stash can be got back' ((git -C "$t\back" show 'refs/old/saved/stash0:a.txt') -eq 'stashed')

# Nothing may be overwritten when it could not be saved.
Set-Content "$dir\a.txt" 'precious'; Set-Content "$t\blocked" 'a file where the folder should be'
$ok = Sync-Checkout "$t\remote.git" $dir "$t\blocked"
Check 'if saving fails, nothing is overwritten' (-not $ok -and (Get-Content "$dir\a.txt") -eq 'precious')

# With -UseGh a GitHub address goes to the GitHub CLI; without it, to git. The pretend gh only records.
New-Item -ItemType Directory "$t\bin" | Out-Null
Set-Content "$t\bin\gh.cmd" "@echo %*>>`"$t\gh-calls`""
$oldPath = $env:Path; $env:Path = "$t\bin;$env:Path"
$null = Sync-Checkout 'https://github.com/someone/thing.git' "$t\gh\thing" "$t\saved2" -UseGh
Check 'signed in: the GitHub CLI downloads' ((Get-Content "$t\gh-calls" -ErrorAction SilentlyContinue) -like 'repo clone someone/thing *')
Remove-Item "$t\gh-calls" -ErrorAction SilentlyContinue
$null = Sync-Checkout "$t\remote.git" "$t\plain\demo" "$t\saved3"
Check 'not signed in: git downloads, the CLI is not used' ((Test-Path "$t\plain\demo\a.txt") -and -not (Test-Path "$t\gh-calls"))
$env:Path = $oldPath

Remove-Item $t -Recurse -Force -ErrorAction SilentlyContinue
"$failures failure(s)"
exit [int]($failures -gt 0)

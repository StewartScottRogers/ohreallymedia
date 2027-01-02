param([Parameter(Mandatory)][string[]]$Root)
# Removes bin, obj and TestResults folders under C:\repos\<Root> that git ignores and that hold no tracked file.
# Run it for a finished lane or a closed project only, never while something is building there.
#   pwsh -NoProfile -File tools/Clear-BuildOutput.ps1 -Root Curl.lanes
$removed = 0; $bytes = 0.0; $skipped = 0; $failed = 0
foreach ($name in $Root) {
    $top = Join-Path 'C:\repos' $name
    if (-not (Test-Path -LiteralPath $top)) { continue }
    $dirs = Get-ChildItem -LiteralPath $top -Recurse -Directory -Force -ErrorAction SilentlyContinue |
        Where-Object { $_.Name -in 'bin', 'obj', 'TestResults' -and $_.FullName.Substring($top.Length) -notmatch '\\(bin|obj|TestResults|node_modules|data|\.git)\\' }
    foreach ($d in $dirs) {
        $parent = $d.Parent.FullName
        $tracked = git -C $parent ls-files -- $d.Name 2>$null
        $listOk = $LASTEXITCODE -eq 0
        git -C $parent check-ignore -q -- $d.Name 2>$null
        $ignored = $LASTEXITCODE -eq 0
        if (-not $listOk -or $tracked -or -not $ignored -or ($d.Attributes -band [IO.FileAttributes]::ReparsePoint)) { $skipped++; continue }
        $size = (Get-ChildItem -LiteralPath $d.FullName -Recurse -Force -File -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum
        try { Remove-Item -LiteralPath $d.FullName -Recurse -Force -Confirm:$false -ErrorAction Stop; $removed++; $bytes += [double]$size }
        catch { $failed++ }
    }
}
"removed $removed folders, {0:N1} GB; skipped $skipped (not ignored or tracked); failed $failed" -f ($bytes / 1GB)

# Says where each repository stopped. Changes nothing.
param(
    [string]$Root,
    [string]$Owner = 'StewartScottRogers',
    [string]$List = (Join-Path $PSScriptRoot '..\site\messages\repositories.json')
)
$ErrorActionPreference = 'Continue'
if (-not $Root) { $Root = Split-Path (Split-Path $PSScriptRoot) }
foreach ($name in (Get-Content $List -Raw | ConvertFrom-Json).PSObject.Properties.Name) {
    $dir = Join-Path $Root $name
    "== $name"
    if (-not (Test-Path (Join-Path $dir '.git'))) { '  NOT HERE'; continue }
    Get-ChildItem (Join-Path $dir 'Tasks\Doing') -Filter *.md -ErrorAction SilentlyContinue |
        Where-Object Name -ne 'README.md' | ForEach-Object { "  task in Doing: $($_.BaseName)" }
    gh pr list -R "$Owner/$name" --json number,title,isDraft --jq '.[] | "  open pull request #\(.number): \(.title) (draft: \(.isDraft))"'
    gh run list -R "$Owner/$name" -L 15 --json workflowName,conclusion,headBranch --jq '[group_by([.workflowName,.headBranch])[] | .[0] | select(.conclusion=="failure")] | .[] | "  failed run: \(.workflowName) on \(.headBranch)"'
    Push-Location $dir
    sh Messages/messages.sh check | ForEach-Object { "  $_" }
    Pop-Location
}

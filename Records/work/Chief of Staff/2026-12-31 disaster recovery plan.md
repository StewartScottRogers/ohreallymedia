# Disaster recovery for the dark factory: plan for approval

Status: approved by Stewart, 2026-12-31. Steps 0 to 2 are done (ohreallymedia Recovery/). Step 3 is written and its restore part tested; the clean-machine proof is outstanding. Step 4 is built and passes a rehearsal on throwaway repositories; the clean virtual machine drill is outstanding. 5 and 6 are not done. Step 2 was proved with pretend tools and on this computer; the clean-machine proof comes with step 3. Second copy: destination not yet chosen.

## Goal
The old computer is destroyed. On a Windows computer anywhere (bare, or long out of date), Stewart signs in,
says "Recover the dark factory", and all ten repositories are working again.

Targets (proposed): lose at most 30 minutes of file work; factory working again within half a day. The second is
untested until the first drill.

## What was found (2026-12-31)
- Repository clones: no unpushed commits or stashes. Surly shows 3,037 modified files; all but one are
  line-ending differences, the one being a 2-line edit in progress. ScOWL has a task in Doing (BL-041).
- Only on this computer: the dark-factory skill, Claude memory (ohreallymedia, ScOWL-Nest), ~/.claude settings,
  hooks and status line, git name and email, sign-ins.
- Workflows use only GITHUB_TOKEN, so releases need no secret from the computer.
- ScOWLy and Snippy already have Documentation/New-Computer.md. Their rule: nothing is copied from the old computer.
- Start scripts install Git, Node, Claude Code, herdr (some: .NET, gh, ByteRover, asciidoctor, playwright).
  They do not install Python, sqlite3, Docker or PowerShell 7. sqlite3 is missing here now.

## Design
1. Backup, independent of Claude: a Windows scheduled task every 30 minutes. For every clone and worktree it
   snapshots tracked and untracked files (not ignored ones) and unpushed commits without touching the working
   tree, and pushes them to refs/backup/<computer>/<name> in the same repository. No branches, no CI runs.
   A secret scan skips suspicious files and reports them; large files are skipped and reported.
   Memory, skills and settings go to BookIdeas.
2. Alarm: if the last good backup is over 2 hours old, or a file was skipped, the Chief of Staff says so.
3. One list of requirements (Recovery/requirements.json in ohreallymedia): name, winget id, minimum version,
   check command. A check script compares the computer with it and installs or updates. Built from the existing
   New-Computer.md guides and each repository's build notes.
4. Bootstrap: Recovery/README.md (public, readable before any sign-in) and Recover.cmd. It installs the basics,
   asks for the GitHub and Claude sign-ins, restores commands and memory, and starts Claude. It must work
   without winget and be safe to run again after any failure.
5. "Recover the dark factory" skill, in stages, each recorded so an interrupted run resumes:
   a. Stewart confirms the old computer is gone; end its GitHub and Claude sessions.
   b. Check and install requirements.
   c. Stale leftovers: stop old sessions; push old clones' unsaved work to its own backup ref; then update.
   d. Clone all repositories into C:\repos.
   e. Put back the latest backup as a branch or worktree for review; never over newer pushed work.
   f. Triage: tasks in Doing, open pull requests, failed or half-done releases, unhandled messages, claims.
   g. Start ten sessions, give the first instruction, check each answers.
   h. Report: recovered, lost (with time of last backup), needed from Stewart.
6. Second copy off GitHub: weekly git bundles of all repositories to a place of Stewart's choosing. Without it,
   losing the GitHub account loses everything.

## Phases and how each is proved
| Phase | Work | Done when |
|---|---|---|
| 0 | Save today's skill and memory to BookIdeas | Files are on GitHub |
| 1 | Backup task and alarm | A deleted test file and an unpushed commit come back from the ref; a planted fake key is not pushed; working trees unchanged |
| 2 | Requirements list and check script | On a clean machine everything reports present; second run changes nothing |
| 3 | Bootstrap and recovery page | Windows Sandbox: from the web page alone to a Claude prompt |
| 4 | Recovery skill | Drill on a clean virtual machine: kill mid-task, recover, every planted loss accounted for |
| 5 | Out-of-date machine drill | Old clones and old tools updated; planted old unsaved work kept |
| 6 | Second copy | A repository restored from bundle alone |
| Ongoing | Drill every 3 months and after any new repository or tool | Result recorded here |

## Failure cases to test
Network drops mid-install; run interrupted and restarted; sign-in expired; winget absent; no administrator rights;
trust prompt closes itself (seen with Surly 2026-12-31); old message claims (expire after a day); backup older
than expected; two computers both running the factory.

## What cannot be recovered
Conversations in progress (task files and job notes are what carry over); changes since the last backup; ignored
files (rebuilt); keys that existed only on the old computer.

## Needs Stewart
1. Approve this plan.
2. Accept that backups of unfinished work are public, like the rest of the work (secrets are scanned out).
3. Keep GitHub, Claude and nuget.org passwords and two-factor recovery codes away from the computer.
4. Choose where the second copy goes (may cost money).
5. For drills: permit Windows Sandbox or a virtual machine to be turned on (administrator, restart).

— Chief of Staff, Oh Really Media

## 2027-01-02: audit branches are never uploaded
`Backup.ps1` skips any worktree on a branch named `audit`, and that branch's unpushed commits. Such work survives a lost
computer only if pushed or copied off it by hand. Not yet done: a rehearsal of recovery on a clean machine since the
repository merges; it needs a clean virtual machine or Windows Sandbox (nested virtualization) and sign-ins.

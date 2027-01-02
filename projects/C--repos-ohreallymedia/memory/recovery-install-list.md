---
name: recovery-install-list
description: "Everything a new or out-of-date computer needs to run the dark factory (Stewart's disaster recovery); keep it current"
metadata:
  node_type: memory
  type: project
  originSessionId: 2dac4f0e-2f0c-4613-8258-7f2bb872c229
  modified: 2027-01-01T04:40:01.754Z
---

Stewart (2026-12-31): the dark factory's disaster recovery must assume the old computer is destroyed, and the new
one is at a recovery site, maybe on another continent, maybe having run this code long ago and out of date.
Keep a record of everything that may have to be installed or updated.

**Why:** recovery must work with nothing from the old machine. **How to apply:** for each item, install if missing,
update if old. Add to this list whenever a new dependency appears. See [[repository-list]], [[dark-factory-start-scripts]].

Versions seen working on 2026-12-31 (Windows 11):

| Item | Version | Needed for | Installed by a start script? |
|---|---|---|---|
| winget | 1.30 | installing the rest | no (comes with Windows) |
| Git for Windows (with bash) | 2.56.1 | all | yes |
| Node.js LTS + npm | 26.15.1 / 11.21.3 | Claude Code, ByteRover | yes |
| Claude Code (npm) | 2.1.358 | all | yes |
| herdr | 0.9.5 | all sessions | yes |
| byterover-cli (npm) + MCP | 3.16.1 | some repositories | yes, where used |
| .NET SDK 10 | 10.0.405 (Surl, Curl pin 10.0.401+; ScOWL*, Snip pin 10.0.405+) | programs | ScOWL, ScOWL-Nest, ScOWL-Wisdom, Snip |
| GitHub CLI `gh` | 2.108.0 | pull requests, releases | ScOWL, ScOWL-Nest, ScOWL-Wisdom, Snip |
| PowerShell 7 `pwsh` | 7.7.1 | dark-factory skill | not seen in any |
| Python 3 | 3.15.3 | ohreallymedia `build.py` | not seen in any |
| Docker Desktop | 29.10.2 | likely ScOWL-Nest databases (inferred) | not seen in any |
| asciidoctor, playwright (npm) | 4.4.0 | Snippy, ScOWLy books | Snippy, ScOWLy |

Also needed: sign-ins (GitHub, Claude; nuget.org for packages), git name and email, commit signing key (Surly).
Not checked yet: per-repository build docs for further tools.

Progress 2026-12-31: plan approved; steps 0 and 1 done (`C:\repos\ohreallymedia\Recovery\`, task `DarkFactory backup`).
Memory and skills are in BookIdeas at `refs/backup/<computer id>/home`. Next: step 2, requirements list and check script.

2026-12-31: step 2 done. The authoritative list is now `C:\repos\ohreallymedia\Recovery\requirements.json`
(check with `Recovery/Check-Computer.ps1`; `-Install` fixes). It adds to the table above: Visual Studio C++ build
tools (Curl, Surl), SQLite, Python packages pyyaml pygments segno cryptography, herdr. Next: step 3.

2026-12-31: step 4 built (skill `recover-dark-factory`, source `Recovery/skill/SKILL.md`). Outstanding: clean-machine drills (steps 3-5), second copy (6), public install path.

2026-12-31: Stewart asked for and got `Recovery\Close-Factory.cmd` (save, then stop) and `Recovery\Panic-Stop.cmd` (lock, back up, stop, sign out). Never run either, or test them unstubbed, without Stewart asking: a first test locked the screen.

Commit signing (set 2027-01-02): SSH key `~/.ssh/surly-signing` with `git config --global commit.gpgsign true`; registered on GitHub as "Commit signing (factory computer)". A new computer needs a new key added to GitHub (Stewart must confirm a passkey there); without the key file, commits fail while gpgsign is true.

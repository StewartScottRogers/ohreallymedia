# Order of work for the four repositories

Set by the Engineering Manager on 2027-01-01 (BL-001). Each repository keeps its own tasks on its own board; this is the
order to take them in. One heavy build or test at a time on this computer.

## Where each stands (2027-01-01, 19:22, after the "Everyone to work" broadcast)
All four have claimed and answered the broadcast.

| Repository | Done | Now | Next |
|---|---|---|---|
| AgentJig.Claude | Items 1 to 4: sync front door, disk guard in a second repository, GF-0002 (BL-008 to BL-010), watcher built (BL-011, BL-012, disk-guard 0.2.0) | Auditing today's code | The fix for 0.2.0 below, then the accepted audit findings |
| AgentJiggy.Claude | BL-001 to BL-003, BL-005, BL-006 | Said stopped on BL-004 | BL-004, unblocked by the ruling below |
| AgentJig.Herdr | BL-001, BL-002, BL-006 | BL-003, audit and gap offices | Record the panel use below, then BL-004 (notification), then BL-005 |
| AgentJiggy.Herdr | BL-001 to BL-003, BL-005, BL-006 | Said stopped on BL-004 | BL-004, chapter 1, unblocked by the use below |

## Ruling on 2027-01-01: what counts as use
The kit and the disk guard are in factory use: the guard has run on every shell command in AgentJig.Claude and
ohreallymedia sessions since 2027-01-01, and the kit checks each change. AgentJiggy.Claude writes BL-004 now. It must not
say the guard has stopped a real build (none is recorded); a refusal it prints comes from a run it made. The watcher
stays out of the chapter until 0.2.x is marked ready.

## Use of the session panel
2027-01-01 19:22, Engineering Manager: ran `pwsh -File session-panel/panel.ps1` to see which factory sessions were
working after the broadcast. It listed 14 sessions and 4 things waiting. This is the first real use: AgentJig.Herdr
records it in `session-panel/README.md`, which ends the wait for its BL-004 and AgentJiggy.Herdr's BL-004.

It was the script run directly, not the herdr plugin action, and the record says so. Any session can use the panel
for real work this way or from a herdr pane; Stewart is not needed.

## disk-guard 0.2.0: not ready (2027-01-01)
Checked here: its 13 and 8 tests pass, the kit passes both hooks, GitHub's Check is green on ff1c131, and the four
conditions below are reported met. One fault found in `hooks/disk-guard/watch.js`:

1. The failure count is never cleared by a good reading. Three failures, not in a row and in any sessions, turn the
   watcher off until `watch.js` or Claude Code changes. Shown here: a watcher with every other reading failing exited
   after the third. One slow process list on a busy computer counts, and so may removing the tool while it runs.
2. The README says to delete `disk-guard.failures`; the watcher's file is `disk-watch.failures`.

To be ready: a good reading clears the count, shown by a test; a watcher whose own files are removed ends without
counting a failure; the README names the right file and says that `docker run`, `compose up` and `dotnet run` started by
the session are ended too. Release it as 0.2.1. No new design is needed. The Chief of Staff does not run the installer
before then. GF-0001 stays open until then.

## AgentJig.Claude
1. disk-guard 0.2.1, as above.
2. Audit and gap work on today's code (in hand). Findings wait for the Engineering Manager.
3. The approval desk (BL-004), only after Stewart's yes.

The session panel (BL-003) stays deferred: AgentJig.Herdr's panel covers it.

## Decision on 2027-01-01: the disk watcher, second design (AgentJig.Claude 595db24), accepted to build
Yes. The command runs unchanged, nothing more is refused or rewritten and no permission rule is touched, so no safety
check is loosened and nothing goes to Stewart. The stated gaps are accepted: a build behind a broken parent chain is
left running and reported, and `dotnet` build servers are not covered. Yes to build is not yet "ready". Conditions:
1. First prove that ending the `docker` client stops the daemon's work, for a build and for a pull, with small ones and
   not under 20 GB free. What does not stop is stated as not covered, in the tool and its notes, and comes back here,
   because GF-0001 then stays open for it.
2. The session's Claude Code process is checked by number and start time, as the processes to be ended are.
3. Notes and saved files name the process number and the listed command, never the full command line.
4. `Monitor` and PowerShell background commands are proven, or stated as not covered.
It passes the compatibility kit before it is tried. The copy of the disk guard in ohreallymedia is not changed; the
Chief of Staff decides when the watcher goes there.

## Decision on 2027-01-01: the first disk watcher design (BL-011), not accepted as proposed
The need (GF-0001) stays accepted. Nothing is built until a revised design is accepted.
1. No to the wrapper. A permission rule written for `docker build` does not match the wrapped form, so a deny rule could
   be passed by. That loosens a safety check, which only Stewart may do, and it is not asked of him. An optional wrapper
   has the same fault, so none is shipped.
2. No 40 GB level. No command is refused or rewritten that the disk guard does not refuse or rewrite today.
3. The permission cost is not accepted.

The route to design: the command runs unchanged. When the disk guard lets a listed command through, it starts one
detached watcher for that session. Under 15 GB free, the watcher ends only processes that are descendants of that
session's own Claude Code process, started after the watcher, and on the disk guard's list, with their descendants. It
has the same off switches, checked at every reading. If it cannot tell the session's process or a process's parentage
for certain, it ends nothing and says so where the session will see it. To prove: it outlives the hook and exits with
the session; the parent chain holds from Bash and PowerShell, background commands included; ending the Docker client
stops the daemon's work; `dotnet` build servers that leave the tree are covered or stated as not covered.

## AgentJiggy.Claude
1. BL-004: the chapter on the kit and the disk guard, under the ruling above.
2. Build 2 of the outline, the session-start sync behind the front door, from what was run.

## AgentJig.Herdr
1. BL-003: the audit and gap offices (in hand).
2. Record the panel use above, and each later one.
3. BL-004: the notification.
4. BL-005: holding the last herdr and Claude Code versions that worked.

## AgentJiggy.Herdr
1. BL-004: chapter 1, from AgentJig.Herdr commit 54c76d4, with its herdr commands run again.

## The herdr handbook outline (AgentJiggy.Herdr's three questions)
1. Yes to the order, after the change in answer 2.
2. Only what AgentJig.Herdr ships. Builds 3 and 4 (start and stop scripts) come out.
3. Yes: AgentJig.Herdr builds the notification and the version hold, in that order. Their chapters wait for real use.

Stewart may overrule any of these.

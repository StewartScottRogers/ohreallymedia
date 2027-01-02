# Order of work for the four repositories

Set by the Engineering Manager on 2027-01-01 (BL-001). Each repository keeps its own tasks on its own board; this is the
order to take them in. One heavy build or test at a time on this computer.

## Where each stands (2027-01-01, 19:22, after the "Everyone to work" broadcast)
All four have claimed and answered the broadcast.

| Repository | Done | Now | Next |
|---|---|---|---|
| AgentJig.Claude | Items 1 to 4: sync front door, disk guard in a second repository, GF-0002 (BL-008 to BL-010), watcher built (BL-011, BL-012, disk-guard 0.2.0) | Fixing | AF-0002, AF-0001, then disk-guard 0.2.1 |
| AgentJiggy.Claude | BL-001 to BL-003, BL-005, BL-006 | Said stopped on BL-004 | BL-004, unblocked by the ruling below |
| AgentJig.Herdr | BL-001, BL-002, BL-006 | BL-003 done (3f1c5f2) | Record the panel use below, then AF-0001, AF-0002 and BL-004 |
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
before then. Ready also needs AF-0001 and AF-0002, accepted later the same day (below). GF-0001 stays open for GF-0003.

## Findings decided on 2027-01-01
| Repository | Accepted | Notes |
|---|---|---|
| AgentJig.Claude | AF-0001, AF-0002, AF-0003, GF-0003 | GF-0003 does not hold back 0.2.1; it is stated in the README, and GF-0001 stays open for it |
| AgentJig.Herdr | AF-0001, AF-0002, AF-0003, GF-0001, GF-0002, GF-0003 | GF-0002 for a design only. The audit was by the code's own engineer, so it is not independent |

## AgentJig.Claude
1. AF-0002: the installer never overwrites or deletes a file that is not ours, and our installed copy still updates.
2. AF-0001: the guard sees builds in loops and if blocks and after `timeout`, `sudo -E`, `!` and `xargs`, and still
   lets harmless commands through.
3. AF-0003 and the rest of disk-guard 0.2.1, as above. Items 1 to 3 must all pass before it is ready.
4. GF-0003: a design for containers, accepted before any build, that cannot stop another session's container.
5. The approval desk (BL-004), only after Stewart's yes.

The session panel (BL-003) stays deferred: AgentJig.Herdr's panel covers it.

## AgentJiggy.Claude
1. BL-004: the chapter on the kit and the disk guard, under the ruling above.
2. Build 2 of the outline, the session-start sync behind the front door, from what was run.

## AgentJig.Herdr
1. Record the panel use above, and each later one.
2. AF-0001 (a missing drive takes the panel off line), then AF-0002 (no time limit on "open").
3. BL-004: the notification.
4. GF-0001 (subfolder tasks), then AF-0003 (a task listed before it can be done).
5. GF-0003: the current herdr release and the two before it, with a daily run, in its own tests.
6. BL-005: holding the last herdr and Claude Code versions that worked.
7. GF-0002 (a question at an idle prompt): a design only, accepted before any build.

## AgentJiggy.Herdr
1. BL-004: chapter 1, from AgentJig.Herdr commit 54c76d4, with its herdr commands run again.

## The herdr handbook outline (AgentJiggy.Herdr's three questions)
1. Yes to the order, after the change in answer 2.
2. Only what AgentJig.Herdr ships. Builds 3 and 4 (start and stop scripts) come out.
3. Yes: AgentJig.Herdr builds the notification and the version hold, in that order. Their chapters wait for real use.

Stewart may overrule any of these.

# Order of work for the four repositories

Set by the Engineering Manager on 2027-01-01 (BL-001). Each repository keeps its own tasks on its own board; this is the
order to take them in. One heavy build or test at a time on this computer.

## Where each stands (2027-01-01, 19:22, after the "Everyone to work" broadcast)
All four have claimed and answered the broadcast.

| Repository | Done | Now | Next |
|---|---|---|---|
| AgentJig.Claude | Items 1 to 4: sync front door, disk guard in a second repository, GF-0002 (BL-008 to BL-010), watcher built (BL-011, BL-012, disk-guard 0.2.0) | disk-guard 0.2.1, ready | GF-0004, then the container note |
| AgentJiggy.Claude | BL-001 to BL-003, BL-005, BL-006 | Said stopped on BL-004 | BL-004, unblocked by the ruling below |
| AgentJig.Herdr | BL-001, BL-002, BL-006 | BL-003 done (3f1c5f2) | Record the panel use below, then AF-0001, AF-0002 and BL-004 |
| AgentJiggy.Herdr | BL-001 to BL-003, BL-005, BL-006 | Said stopped on BL-004 | BL-004, chapter 1, unblocked by the use below |

## Ruling on 2027-01-01: what counts as use
The kit and the disk guard are in factory use: the guard has run on every shell command in AgentJig.Claude and
ohreallymedia sessions since 2027-01-01, and the kit checks each change. AgentJiggy.Claude writes BL-004 now. It must not
say the guard has stopped a real build (none is recorded); a refusal it prints comes from a run it made. The watcher
may enter the chapter now that 0.2.1 is ready, from what was run.

## Use of the session panel
2027-01-01 19:22, Engineering Manager: ran `pwsh -File session-panel/panel.ps1` to see which factory sessions were
working after the broadcast. It listed 14 sessions and 4 things waiting. This is the first real use: AgentJig.Herdr
records it in `session-panel/README.md`, which ends the wait for its BL-004 and AgentJiggy.Herdr's BL-004.

It was the script run directly, not the herdr plugin action, and the record says so. Any session can use the panel
for real work this way or from a herdr pane; Stewart is not needed.

## disk-guard 0.2.1 (d0aa410): ready (2027-01-01)
0.2.0 was not ready (the watcher never cleared its failure count); AF-0001 and AF-0002 were added to the conditions.
Checked here at dc211c1: 44 tests pass; the kit passes both hooks; GitHub's Check passed on d0aa410; the listed loop,
`if` and wrapper forms are seen and harmless commands are not; a watcher with every other reading failing keeps running;
on a copy of ohreallymedia's files the installer updates 0.1.0 to 0.2.1, refuses when a file is not ours and leaves it
on removal. The live runs on 2.1.358, 357 and 356 are as reported, not repeated here.

The Chief of Staff decides when it is installed, from AgentJig.Claude with its history:
`node compat/install.js disk-guard C:/repos/ohreallymedia`. Off and removal are in its README.

Known limits, stated there: a running container is not stopped; nested shells, orphaned jobs, `dotnet` build servers,
Gradle and Maven are not ended; under 15 GB the session's `docker run`, `compose up` and `dotnet run` are ended too.
GF-0001 stays open for containers.

## Decisions on 2027-01-01: containers (BL-016) and GF-0004
- `Design/container-stop.md` accepted: the watcher stops no container and makes no Docker call. When it ends a
  `docker run` or `compose` command, its note says a container may still be running: check with `docker ps`. No
  `--cidfile` case. This goes in a later release and does not hold back 0.2.1.
- GF-0004 accepted: the shared test kit also injects a missing program that a tool starts and a failing network call.

## Findings decided on 2027-01-01
| Repository | Accepted | Notes |
|---|---|---|
| AgentJig.Claude | AF-0001, AF-0002, AF-0003, GF-0003, GF-0004 | GF-0003 does not hold back 0.2.1; it is stated in the README, and GF-0001 stays open for it |
| AgentJig.Herdr | AF-0001, AF-0002, AF-0003, GF-0001, GF-0002, GF-0003 | GF-0002 for a design only. The audit was by the code's own engineer, so it is not independent |

## AgentJig.Claude
1. Items done: AF-0001, AF-0002, AF-0003 and disk-guard 0.2.1.
2. GF-0004: a missing program and a failing network call in the test kit.
3. The container note in the watcher (BL-016), then close BL-016.
4. The approval desk (BL-004), only after Stewart's yes.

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

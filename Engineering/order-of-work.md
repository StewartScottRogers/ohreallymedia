# Order of work for the four repositories

Set by the Engineering Manager on 2027-01-01 (BL-001). Each repository keeps its own tasks on its own board; this is the
order to take them in. One heavy build or test at a time on this computer.

## Where each stands (2027-01-01, 19:22, after the "Everyone to work" broadcast)
All four have claimed and answered the broadcast.

| Repository | Done | Now | Next |
|---|---|---|---|
| AgentJig.Claude | Items 1 to 4: sync front door, disk guard in a second repository, GF-0002 (BL-008 to BL-010), watcher built (BL-011, BL-012, disk-guard 0.2.0) | disk-guard 0.2.1, ready | GF-0004, then the container note |
| AgentJiggy.Claude | BL-001 to BL-003, BL-005, BL-006 | Said stopped on BL-004 | BL-004, unblocked by the ruling below |
| AgentJig.Herdr | BL-001, BL-002, BL-006 | BL-005 and the finished-and-unseen list done | List marked sessions |
| AgentJiggy.Herdr | Chapter 1 written | Merged into AgentJig.Herdr as `Handbook/` | None of its own |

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

## Decisions on 2027-01-01: AgentJig.Herdr's two designs
- Version hold (BL-005): herdr only, now. The start script reads GitHub's public API without signing in; no
  `contents: write`, no `gh`. A release has passed only if a daily run succeeded and started after it was published.
  Any doubt skips the update and the start carries on. Only AgentJig.Herdr's script changes; herdr is one install per
  computer, so the rollout to every start script is the Chief of Staff's. Claude Code is not held yet.
- Question at an idle prompt: list finished and unseen sessions now, apart from "Waiting on Stewart" and without a
  notification. Later the agent marks itself blocked (AgentJig.Claude, design first). Screens are not read.

## Decision on 2027-01-01: marking a session blocked (`Design/session-question.md`, c4dea1d), accepted
Build only after AgentJiggy.Claude is merged into `Handbook/`. A Stop with no question also takes the report back; the
hook returns no decision; no word of the message reaches a file or an error; switching off never strands a blocked pane;
the README says what is lost or over-counted. After the four proofs, one real session records right and wrong markings by
hand. AgentJig.Herdr's GF-0002 stays open until it is judged ready.

## Decision on 2027-01-01: second design for the question mark (02b1a40), accepted
The first design failed its first proof: herdr 0.9.5 ignores a reported `blocked` for Claude Code. The hook instead
marks the pane with `report-metadata` (token `asks=yes`), for 24 hours. The six conditions carry over; it is proved on
herdr 0.9.3, 0.9.4 and 0.9.5; no popup yet. The handbook merge is done, so it may be built. AgentJig.Herdr's panel lists
a marked session that is idle or done under "Waiting on Stewart".

## Decision on 2027-01-01: scheduled checks clear the question mark
(a) for now: in its own session AgentJig.Claude ends each message with `Waiting on you:` while something really waits. A
real wait that drops off counts as wrong in the trial; after the first, it looks into telling a typed prompt from a
scheduled one (look only). No other repository is asked to add the line. The tool is not ready while a mark depends on an
agent remembering it.

## Judged on 2027-01-01 (AgentJig.Herdr at 73516ae)
- Finished, unseen sessions (BL-022): ready. 43 panel checks pass and the list shows on the real herdr; no pane is read.
- herdr version hold (BL-005): built as decided; 12 checks pass, and run by hand here it read GitHub and herdr.dev and
  allowed 0.9.5. Not ready for other repositories until one real start of AgentJig.Herdr has run it. A rollout also has
  to carry the `version-hold/` folder, and protects the computer only once every start script asks.

## session-question after four hours (ab7d9ef): not ready (2027-01-02)
Eleven right marks and no wait lost with the line in use, but one wait in one session. Run here, the rule misses numbered
choices, "Type one of these", "I need your yes" and a question followed by two paragraphs, and marks a rhetorical heading.
Next: look into telling typed prompts from scheduled ones (look only); put those cases in the tests and README; record at
least 20 turns that end without the line.

## Decision on 2027-01-02: turns nobody typed (60da52d), build it
Replaces condition 1: a finished background task or a scheduled prompt neither clears the mark when it starts nor when it
ends asking nothing. Only hashes of scheduled prompts are kept; where the release does not give what is needed, it behaves
as before; proved on 2.1.356 to 358. A mark left after its question was answered counts as wrong. Once it is live there,
AgentJig.Claude writes the line only when it first asks, and the 20 turns are counted from then.

## AgentJig.Claude
1. Items done: AF-0001, AF-0002, AF-0003 and disk-guard 0.2.1.
2. GF-0004: a missing program and a failing network call in the test kit.
3. The container note in the watcher (BL-016), then close BL-016.
4. The approval desk (BL-004), only after Stewart's yes.
5. BL-027: build the second design in `Design/session-question.md`, as decided below.

The session panel (BL-003) stays deferred: AgentJig.Herdr's panel covers it.

## AgentJiggy.Claude
1. BL-004: the chapter on the kit and the disk guard, under the ruling above.
2. Build 2 of the outline, the session-start sync behind the front door, from what was run.

## AgentJig.Herdr
AF-0001 to AF-0003, GF-0001 and GF-0003 are closed (BL-007 to BL-011). The handbook is now its `Handbook/` folder.
1. Done: herdr is held (BL-005, 817a4ab) and finished, unseen sessions are listed (BL-022, panel 0.4.0).
   Record the first real start that runs the version check.
2. GF-0002: list a marked session under "Waiting on Stewart", as decided below.
3. Record each real use of the panel.
4. The handbook: chapter 1 is written (BL-017). Later chapters wait for real use.

## The herdr handbook outline (AgentJiggy.Herdr's three questions)
1. Yes to the order, after the change in answer 2.
2. Only what AgentJig.Herdr ships. Builds 3 and 4 (start and stop scripts) come out.
3. Yes: AgentJig.Herdr builds the notification and the version hold, in that order. Their chapters wait for real use.

Stewart may overrule any of these.

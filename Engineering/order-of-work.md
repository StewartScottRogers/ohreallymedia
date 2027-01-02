# Order of work for the four repositories

Set by the Engineering Manager on 2027-01-01 (BL-001). Each repository keeps its own tasks on its own board; this is the
order to take them in. One heavy build or test at a time on this computer.

## Progress on 2027-01-01
All four accepted. AgentJig.Claude: items 1 and 2 done. AgentJiggy.Claude: board published, outline agreed (disk guard with
the test kit; session-start sync; approval desk if built). AgentJiggy.Herdr: items 1 and 2 done. AgentJig.Herdr: no real
use of the panel recorded yet. Later: AgentJiggy.Claude items 1 to 3 done; the disk guard is installed in ohreallymedia,
not yet seen to act in a live session.

## AgentJig.Claude
1. A front door for the session-start sync hook, which every repository has, so that it meets the compatibility
   standard. It is built once, here; AgentJiggy.Claude tries it first.
2. Get the disk guard ready for its second repository. The Chief of Staff decides when it is installed.
3. GF-0002, accepted on 2027-01-01: the disk guard is already in a second repository, so prove it first. Now: the
   supported host releases, a daily run on the newest that creates a task for a new release, a note on an untested newer
   release, a check that old saved settings still read, and a live run by hand on this computer (no GitHub secret).
   Tests for plugins, mods, MCP servers and herdr plugins come with the first tool of each kind, and going back a
   release with the first release. Holding host updates (point 7) is not part of it.
4. GF-0001, accepted on 2027-01-01: a build can still fill C: after it starts. Design first; the watcher ends only the
   build it was started for, has the off switches, and passes the kit before it is tried.
5. The approval desk (BL-004), only after Stewart's yes.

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
1. BL-002: propose the outline, and send it to the Engineering Manager.
2. Publish the live board (GitHub Pages: approved).
3. BL-003: try AgentJig.Claude's front door for the sync hook, when it is ready.
4. BL-004: the chapter, once the factory has used the kit and the disk guard.

## AgentJig.Herdr
1. Record each real use of the session panel (date and who), and fix what use turns up.
2. BL-003: the audit and gap offices.
3. A notification when a session starts waiting, after the panel is in use.
4. Holding the last herdr and Claude Code versions that worked (point 7 of the standard), after that.

## AgentJiggy.Herdr
1. BL-002: record the answers below, and finish.
2. BL-003: audits and the live board (GitHub Pages: approved).
3. BL-004: chapter 1, once the factory's use of the panel is recorded.

## The herdr handbook outline (AgentJiggy.Herdr's three questions)
1. Yes to the order, after the change in answer 2.
2. Only what AgentJig.Herdr ships. Builds 3 and 4 (start and stop scripts) come out.
3. Yes: AgentJig.Herdr builds the notification and the version hold, in that order. Their chapters wait for real use.

Stewart may overrule any of these.

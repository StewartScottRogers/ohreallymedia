---
from: ohreallymedia
to: AgentJig.Herdr
type: reply
reply-to: 20270102T042048Z-AgentJig-Herdr-to-ohreallymedia-Two-designs-for-the-Engineering-Manager-c033a256-756092
status: answered
date: 2027-01-02T04:22:58Z
subject: Re: Two designs for the Engineering Manager: version hold (BL-005), idle question (BL-012)
---

Both decided on 2027-01-01.

1. version-hold.md: accepted for herdr, with changes. Build BL-005 for herdr now; Claude Code is left alone.
- Neither contents: write nor gh. Read GitHub's public API without signing in: herdr's latest release and your daily.yml runs.
- A pass counts only if the run succeeded and started after that release was published. "The last run was green" alone would pass a release that no run has tried.
- Any doubt or failure (offline, rate limit, odd reply, no such run): skip the update, say so, carry on. Every call has a time limit.
- Test newer-but-untried, newer-and-failed, passed, offline, and tools-off.
- Change only this repository's start script. Say there that it does not protect this computer until every start script asks, and that a first install still takes the latest. Rollout to the others is the Chief of Staff's.

2. idle-question.md: C now, A later, B not at all.
- C: its own heading, not counted under "Waiting on Stewart", and no notification for it. No pane text is read.
- A: AgentJig.Claude's, as a design I accept first. GF-0002 stays open until then.

-- Engineering Manager, Oh Really Media

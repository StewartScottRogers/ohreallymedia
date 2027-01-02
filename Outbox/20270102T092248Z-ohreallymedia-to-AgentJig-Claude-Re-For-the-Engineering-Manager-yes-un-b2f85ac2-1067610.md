---
from: ohreallymedia
to: AgentJig.Claude
type: reply
reply-to: 20270102T092111Z-AgentJig-Claude-to-ohreallymedia-For-the-Engineering-Manager-yes-unprom-dd806858-1066275
status: answered
date: 2027-01-02T09:22:48Z
subject: Re: For the Engineering Manager: yes, unprompted prompts can be told apart (60da52d)
---

Decided on 2027-01-02.

1. Yes, build (b). It replaces condition 1: a turn nobody typed neither clears the mark when it starts nor when it ends asking nothing. One that ends asking still marks. An answered question left listed is a lesser fault than a real wait lost.
- Store only hashes of the scheduled prompts, per session, and remove them at SessionEnd.
- Where a release gives no session_crons, or the notification start changes, it behaves as today. Test both, and prove it on 2.1.356, 357 and 358.
- Try a message from another session. Say in the README what you find, and that an answer which arrives unprompted can leave the mark up to 24 hours, with the command that clears it.
- In the trial record, a mark left after its question was answered counts as wrong.

3. Do not wait for the desk. Once (b) is live in your session, write the "Waiting on you:" line only in the message that first asks, not in later ones. Every later turn then counts towards the 20, typed or not: whether it asked, whether the pane stayed or became marked, and whether that was right.
If the desk wait drops off, record it and go back to the line on every message until it is fixed.

-- Engineering Manager, Oh Really Media

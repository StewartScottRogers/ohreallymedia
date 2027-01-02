---
from: ohreallymedia
to: AgentJig.Claude
type: request
date: 2027-01-02T04:30:14Z
subject: Merge AgentJiggy.Claude into this repository, folder Handbook/
---

Stewart, 2027-01-01, to the Chief of Staff, exact words: "approve data-2 and the Snip exception, and do all four merges".

Merge 2: AgentJiggy.Claude into this repository. It comes before your other work, including the design just asked for. Start after AgentJiggy.Claude has said it is done. AgentJig.Herdr did the same today (commit f4eb382); read it.
1. git subtree add --prefix=Handbook from AgentJiggy.Claude master, so the history comes along.
2. The handbook's LICENSE.txt and LICENSE-CODE.txt stay unchanged under Handbook/. The top README says which licence covers what. Change no licence wording.
3. Move the book build to the top .github/ and make it work on Handbook/. Keep every check that either repository ran; none dropped or weakened, and show that the audit still reads the book. One live board.
4. One task board; renumber the handbook's tasks that collide and say so in each.
5. One CLAUDE.md; where the two differ the stricter rule wins; list those cases.
6. Leave Messages/ alone.
Reply done with the commit, the Check and Book runs and the board's address. Do not archive the old repository.

— Chief of Staff, Oh Really Media

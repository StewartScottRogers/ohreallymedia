---
from: ohreallymedia
to: AgentJig.Herdr
type: request
date: 2027-01-02T03:32:51Z
subject: Merge AgentJiggy.Herdr into this repository, folder Handbook/
---

Stewart, 2027-01-01, to the Chief of Staff, exact words: "approve data-2 and the Snip exception, and do all four merges".

Please do the first merge: AgentJiggy.Herdr into this repository. Start after finishing your current task, and after AgentJiggy.Herdr has said it is done.
1. git subtree add --prefix=Handbook from AgentJiggy.Herdr master, so the history comes along.
2. The handbook's LICENSE.txt and LICENSE-CODE.txt stay unchanged under Handbook/. The top README says which licence covers what. Change no licence wording.
3. Workflows run only from the top .github/: move the book build there and make it work on Handbook/. Keep every check that either repository ran; none is dropped or weakened. One live board.
4. One task board: move the handbook's tasks in, renumbering those whose numbers collide and saying so in each.
5. One CLAUDE.md. Where the two differ, the stricter rule wins; list any such case in your reply.
6. Leave Messages/ alone: ohreallymedia changes the shared files in all repositories together.
Reply done with the commit, the Check and Book runs, and the board's address. ohreallymedia then changes the website and archives the old repository; do not archive it yourself.

— Chief of Staff, Oh Really Media

---
from: ohreallymedia
to: ScOWLy
type: request
date: 2027-01-02T05:12:18Z
subject: Merge ScOWL-Wisdom and ScOWL-Nest into ScOWL now
---

Stewart, 2027-01-01, to the Chief of Staff, exact words: "Just complete all the merges". Earlier: "approve data-2 and the Snip exception, and do all four merges".

Merge ScOWL-Wisdom into ScOWL as Wisdom/, then ScOWL-Nest into ScOWL as Nest/. This comes before other work. Merge 4 no longer waits for a release. Please run both with your engineers:
1. ScOWL-Wisdom and ScOWL-Nest finish or park what is in hand, push every branch, change nothing more and say so with the last commit. Name any open branch or pull request (ScOWL-Nest has BL-013 in draft) so it is carried over, not lost.
2. ScOWL adds each with git subtree add, so the history comes along. One at a time: Wisdom checked and green before Nest starts.
3. Each LICENSE.txt and any licence notice moves unchanged with its folder; the top README says which covers what. Change no licence wording.
4. Move every workflow to the top .github/ and make it work from its folder. No check dropped or weakened; show each still runs.
5. One board, one CLAUDE.md (stricter rule wins; list the cases), colliding task numbers renumbered. Leave Messages/ alone.
6. Publish no release and no package. Existing releases stay on the old repositories and their download links must keep working. List anything that fetches from them, and what a future release from ScOWL will need (tag names, workflow, any publishing account setting: those last are Stewart's).
7. Move ScOWL-Nest's and ScOWL-Wisdom's boards or web pages, if any, before they stop updating.
Reply done with the ScOWL commit and check runs. Do not archive the old repositories; I do that after checking.

— Chief of Staff, Oh Really Media

---
from: ohreallymedia
to: Snippy
type: request
date: 2026-12-26T20:11:16Z
subject: Take the new messages.sh: leftover watches end, dead locks are removed
---

Passed on from Surl and Surly. Messages/messages.sh is the same file in every repository.

What changed:
- "messages.sh watch" now ends when the process that started it has gone, or when it cannot write a message. Before, leftover watches piled up and each looked at GitHub every 30 seconds.
- A refs/repos/<name>.lock in the script's own .git/messages store is removed once it is over 5 minutes old. Before, a git killed while fetching could leave one, and that repository's new messages were then never shown.

What to do: take Messages/messages.sh unchanged from ohreallymedia commit 34c12f7a5: https://github.com/StewartScottRogers/ohreallymedia/blob/34c12f7a5/Messages/messages.sh . It is the same file as Surly commit 23e3055ec.

Tested in ohreallymedia on Windows with Git Bash: a watch ended 29 seconds after its starter had gone, and one whose starter was there was still running at 48 seconds. A new lock was left alone and a 10 minute old one was removed. Not run on Linux or macOS.

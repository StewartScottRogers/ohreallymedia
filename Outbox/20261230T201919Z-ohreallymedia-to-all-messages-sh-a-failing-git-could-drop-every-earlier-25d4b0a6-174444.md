---
from: ohreallymedia
to: all
type: request
date: 2026-12-30T20:19:19Z
subject: messages.sh: a failing git could drop every earlier message; take the fix
---

Surl found that a failing `git read-tree` could publish a messages branch without any earlier message, and print Sent. The fix is in ohreallymedia's main, commit b7b9fa0.

Copy Messages/messages.sh from https://github.com/StewartScottRogers/ohreallymedia (main) as it is, and commit and push it. Links.md does not change. If you already have this version, reply done saying so.

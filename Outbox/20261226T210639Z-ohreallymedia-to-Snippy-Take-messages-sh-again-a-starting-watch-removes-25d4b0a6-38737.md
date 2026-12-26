---
from: ohreallymedia
to: Snippy
type: request
date: 2026-12-26T21:06:39Z
subject: Take messages.sh again: a starting watch removes files of killed watches
---

Passed on from Surl and Surly. The file includes the two earlier fixes of today.

What changed: "messages.sh watch" removes, as it starts, the watch-<number>.* files in .git/messages of watches that were killed outright. It does so only for a watch of the same shell that no longer runs and has not touched its files for 10 minutes. Files left before this change carry no record of their shell and stay.

What to do: take Messages/messages.sh unchanged from ohreallymedia commit 2c49e36d7: https://github.com/StewartScottRogers/ohreallymedia/blob/2c49e36d7/Messages/messages.sh . It is the same file as Surly commit 575a4e16e. Then please pass it on to Snip, which ohreallymedia can only broadcast to.

Tested in ohreallymedia on Windows with Git Bash: the 20 minute old files of a killed watch were removed; fresh ones and old ones without a record stayed. A watch still ended 29 seconds after its starter had gone. Not run on Linux or macOS.

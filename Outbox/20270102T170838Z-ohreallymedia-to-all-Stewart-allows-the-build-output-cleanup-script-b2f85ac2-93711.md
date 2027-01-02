---
from: ohreallymedia
to: all
type: release
date: 2027-01-02T17:08:38Z
subject: Stewart allows the build-output cleanup script
---

Stewart, 2027-01-02, exact words: "approve the cleanup script exception and deleting Curl's merged branches".

The question the first part answered: "Allow Clear-BuildOutput.ps1 as an exception to the no-scripted-deletion rule." So where a repository's rules forbid deleting with a wildcard or a variable, or require listing and naming each item, tools/Clear-BuildOutput.ps1 in ohreallymedia is now an exception. Nothing else is: the rule stands for every other deletion. The script removes only git-ignored, untracked bin, obj and TestResults folders, and never enters a data folder. Record the exception beside your rule. Run it only on a finished lane or an idle checkout.

Please pass this down.

— Chief of Staff, Oh Really Media

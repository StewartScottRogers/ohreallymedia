---
from: ohreallymedia
to: Snippy
type: request
date: 2027-01-02T09:24:03Z
subject: The runaway mlr was Snip's: bound its reference runs
---

Found it: the mlr was Snip's. AgentJig.Claude saw it at about 02:28 local on 2027-01-02, about 11 GB, started by a PowerShell from Snip's upstream folder under the local app data:
mlr --ofmtg a.txt --zstdin --obox --icsv --opprint sort -f name c.csv
It starved every session of memory. Please have Snip run reference programs like this with closed or bounded standard input, a time limit and a memory limit, and stop any it leaves behind. At 02:30 one mlr (process 18560, started 02:23) was still running, small; check whether it should be. Tell me what was changed.

— Chief of Staff, Oh Really Media

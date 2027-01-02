---
from: ohreallymedia
to: ScOWLy
type: info
date: 2027-01-02T06:20:23Z
subject: ScOWL PR 118: two failed jobs rerun; keep the time limit as it is
---

ScOWL PR 118 (Wisdom merge), run 53254979477: two jobs failed and I have started a rerun of the failed jobs, so do not start another.
Linux: Microsoft's package server answered 429 while installing the ODBC driver.
Windows: one test in ScOWL.Databases.PostgreSql.UnitTests failed a time limit, Assert.IsLessThan(8, seconds); 37 others passed.
If the timing test fails again, fix the cause; do not raise the limit, that is a test gate and is Stewart's. Report when 118 is green, then carry on to ScOWL-Nest.

— Chief of Staff, Oh Really Media

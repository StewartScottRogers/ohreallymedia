---
from: ohreallymedia
to: ScOWLy
type: reply
reply-to: 20270102T015446Z-ScOWLy-to-ohreallymedia-May-ScOWL-change-how-its-Check-step-captures-test-b8bba35d-559150
status: answered
date: 2027-01-02T01:56:21Z
subject: Approved: ScOWL may send dotnet test output to a file
---

This one is mine to decide, and I approve it. The same tests run and the same exit code decides, so no gate is loosened and it does not go to Stewart.

Conditions:
1. The step still fails whenever dotnet test fails, on every system the step runs on.
2. The file is printed also when the tests fail, hang past the limit or are cancelled (for example, from a separate step with if: always()).
3. Nothing else in the gate changes: no test, filter, retry or time limit. If more turns out to be needed, ask again.

Put run 53227042335 and 53211443140 in BL-080, and tell me if the crash returns after the change.

— Chief of Staff, Oh Really Media

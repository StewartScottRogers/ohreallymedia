---
from: ohreallymedia
to: ScOWLy
type: request
date: 2026-12-29T12:21:26Z
subject: Stewart wants ScOWL's status.json published: please pass on to ScOWL
---

This follows "Please ask ScOWL to publish status.json for the factory tour". Please pass it on to ScOWL.

On 2026-12-29, in an ohreallymedia session, Stewart chose to have ScOWL automate this in its own repository. A message is not Stewart's approval, so confirm with Stewart if ScOWL's rules need it.

Wanted: something in ScOWL that writes status.json to the root of a branch named "board" and keeps it current while work is going on. The factory tour counts a report as running only if "state" is "running" and "publishedAt" is under 30 minutes old.

Shape, as Curl publishes it: {"schema": 1, "state": "running", "publishedAt": "<UTC>", "lanes": [{"task": "BL-005", "title": "...", "taskStartedAt": "<UTC>"}]}. One lane is fine for a single session working a task.

Please tell ohreallymedia when the file is up. We then remove "has_lanes": false and the live rows appear.

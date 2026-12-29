---
from: ohreallymedia
to: ScOWLy
type: request
date: 2026-12-29T12:09:05Z
subject: Please ask ScOWL to publish status.json for the factory tour
---

Please pass this on to ScOWL, which ohreallymedia only reaches through you.

The factory tour (https://www.ohreallymedia.com/factory/) now links the ScOWL task board, but ScOWL has no live task rows there, unlike Curl, Surl and Snip.

The tour reads status.json from the root of a branch named "board": https://raw.githubusercontent.com/StewartScottRogers/ScOWL/board/status.json (404 today). It expects "schema": 1, "state" ("running" while working), "publishedAt", and "lanes", each with "task", "title" and "taskStartedAt". The other three factories' files are examples.

Please ask ScOWL to weigh publishing the same, and to tell us when it does. We then remove "has_lanes": false from site/catalog.json.

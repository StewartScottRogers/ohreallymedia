---
name: read-before-handled
description: "Mark a message handled only by an id whose text I have read; never loop \"handled\" over a fresh check"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 5d0decf5-1fa6-4a1a-844a-c90770bff364
  modified: 2027-01-01T09:03:36.700Z
---

Mark messages handled one by one, using only ids whose full text was displayed to me. Do not run `for id in $(check); handled`.

**Why:** on 2027-01-01 that loop closed messages that had arrived after the last read, or whose output was cut off. ScOWLy's request to publish sat unanswered for an hour.

**How to apply:** read, then pass the same literal ids to `handled`. If output was truncated, read the rest first.

Happened again the same evening despite this note: two requests for Stewart (a release and a safety check) were closed unseen by such a loop.

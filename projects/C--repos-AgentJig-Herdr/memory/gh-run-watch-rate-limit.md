---
name: gh-run-watch-rate-limit
description: "GitHub answered 403 \"rate limit exceeded\" during several gh run watches; cause not established"
metadata:
  node_type: memory
  type: feedback
  originSessionId: f5b7de91-6ea6-4ce5-a51b-d585e77e744b
  modified: 2027-01-02T05:42:55.994Z
---

Watch GitHub runs with `gh run watch <id> -i 60`, one watcher at a time.

**Why:** on 2027-01-01 a watch ended in HTTP 403 "API rate limit exceeded". `gh api rate_limit` just after showed only 67 of 5000 used, so the cause is not established; overlapping 3-second polling may have tripped a short-term limit.

**How to apply:** when runs sit queued, check once later instead of watching each commit.

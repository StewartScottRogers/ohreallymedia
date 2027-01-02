---
name: warn-before-alerts
description: Warn Stewart before any work that will raise security alerts or other alarming dialogs on this computer
metadata:
  node_type: memory
  type: feedback
  originSessionId: 5d0decf5-1fa6-4a1a-844a-c90770bff364
  modified: 2027-01-01T14:40:36.059Z
---

Do not let any agent do work that makes Windows Defender (or similar) raise alerts on this computer without telling Stewart first what will appear and getting a yes. Use a container or CI runner instead. When delegating such work, write that limit into the brief.

**Why:** on 2027-01-01 Snip scanned variants of a flagged library here, and Protection history filled with "Severe" trojan items. Stewart: "It scared the shit out of me." I had asked for the testing and set no such limit.

**How to apply:** include the limit in any brief touching detected files, security testing or anything destructive-looking.

---
name: factory-disk-limit
description: "C: is 1 TB since 2027-01-02; RAM (32 GB) is now the likelier limit when all sessions work"
metadata:
  node_type: memory
  type: project
  originSessionId: c9a2439f-66e1-4ffc-ac68-31ad302efda9
  modified: 2027-01-02T16:05:20.498Z
---

On 2027-01-02 Stewart grew the VM disk to 1 TB and C: was extended to 999.8 GB (805 GB free). The disk limits on lanes were lifted. The old 249 GB C: once fell to 3 GB free with all sessions working.

**Why:** builds fail and Claude Code kills watchers when disk or RAM runs out; one Snip audit run reached about 12 GB of RAM.

**How to apply:** check free space in the half-hourly check and broadcast a slow-down below 50 GB. Clear finished build output with `tools/Clear-BuildOutput.ps1`. Watch RAM too. See [[factory-machine-vm]].

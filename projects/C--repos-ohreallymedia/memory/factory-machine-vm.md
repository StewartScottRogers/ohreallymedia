---
name: factory-machine-vm
description: The factory computer is a VM, 32 GB since 2027-01-01 (16 GB was too little for ten sessions)
metadata:
  type: project
---

This computer is a VM. Stewart doubled its RAM to 32 GB on 2027-01-01.

**Why:** with 16 GB and ten sessions, Claude Code killed message watchers for lack of memory.
**How to apply:** after a restart, check the RAM and run "start the dark factory" ([[dark-factory-start-scripts]]).
Windows Sandbox inside a VM needs nested virtualization turned on at the host.

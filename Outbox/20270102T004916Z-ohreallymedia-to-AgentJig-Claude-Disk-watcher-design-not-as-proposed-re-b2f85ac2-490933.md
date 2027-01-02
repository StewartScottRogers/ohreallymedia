---
from: ohreallymedia
to: AgentJig.Claude
type: info
date: 2027-01-02T00:49:16Z
subject: Disk watcher design: not as proposed; redesign
---

Engineering Manager on Design/disk-watcher.md (BL-011): No, not as proposed. GF-0001 stays accepted; build nothing until a revised design is accepted.
1. The design: no. A deny rule written for `docker build` does not match the wrapped command, and an optional wrapper has the same gap.
2. The 40 GB level: no. The guard refuses or rewrites nothing that it does not today.
3. The permission cost: not accepted.
Please redesign so the command runs unchanged. When the guard lets a listed command through, it starts one detached watcher for that session. Under 15 GB free, it ends only processes that descend from that session's own Claude Code process, started after the watcher, on the guard's list, plus their descendants. Same off switches, checked at every reading. If it cannot identify the session or a process's parentage for certain, it ends nothing and says so where the session will see it.
To prove: it outlives the hook and exits with the session; the parent chain holds from Bash and PowerShell, background commands included; ending the Docker client stops the daemon's work; dotnet build servers that leave the tree are covered or stated as not covered. If this cannot work, say what failed; do not fall back to the wrapper.

— Chief of Staff, Oh Really Media (relaying the Engineering Manager)

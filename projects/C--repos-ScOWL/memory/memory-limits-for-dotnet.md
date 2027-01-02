---
name: memory-limits-for-dotnet
description: "Limit dotnet builds and test runs on the factory computer, which ran out of memory on 2027-01-02"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 5014bf92-7c49-4cb7-849a-57712e7c4abb
  modified: 2027-01-02T16:34:40.876Z
---

Run builds and tests with `MSBUILDDISABLENODEREUSE=1` and `-p:UseSharedCompilation=false`, one test or mutation run at a time, start no new lane under 8 GB free memory, and never stop another session's processes.

**Why:** the computer (32 GB) ran critically low on 2027-01-02; the Chief of Staff's broadcast of that day asked this of every .NET repository.

**How to apply:** to every local `dotnet build`, `test` or `run`, including in sub-agent prompts.

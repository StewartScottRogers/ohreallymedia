---
name: restart-after-disk-2027-01-01
description: Open item after the 2027-01-01 disk upgrade - C: not yet extended; delete once done
metadata:
  node_type: memory
  type: project
  originSessionId: 2bb95fe2-2492-44e5-a615-8330b98f35a9
  modified: 2027-01-02T01:16:14.544Z
---

Factory restarted 2027-01-01 after the VM disk grew to 500 GiB ([[factory-disk-limit]]). Still open:
C: is still 249 GB because the 1 GB recovery partition (number 4) sits right after it. Extending needs an administrator
prompt, which is Stewart's. Free space was 59 GB on the evening of 2027-01-01. Delete this note once C: is extended.

## Wind-down, 2027-01-02 (Stewart: "complete all current work and do not start new work ... then prepare to log out so I can increase the disk space")
Broadcast sent 10:27Z; each repository reports "closed" with what it parked. Disk 500 GB, 250 unallocated; recovery
partition 4 (1 GB) blocks extending C:. Start no new work until Stewart is back and says so.
**On return:** read the closing reports, confirm C: size, then start the dark factory (skill dark-factory) if asked,
start the message watcher and the half-hourly CronCreate, remove empty folders `C:\repos\AgentJig` and
`C:\repos\AgentJiggy.Herdr`, and roll out nothing new without asking.

Disk clean (Stewart chose "1", 2027-01-02): delete build output and leftovers only; keep .lanes/.audit/.gap/.logs folders. Done: Snip, leftovers (9.2 GB+). Still to do as each closes: Surl, Surly, Curl, Curl.lanes, ScOWL, ScOWL.scratch, with scratchpad script Remove-BuildOutput.ps1 (git-ignored, untracked bin/obj/TestResults only).


Build output deleted for Surl, Surly, ScOWL too (free 39 GB). Left: Curl and Curl.lanes after Curl reports closed. Closed: everyone but Curl (11:18Z). Keep Surl.audit and Surl.lanes through disk work.

## Dark factory stopped (Stewart: "stop the dark factory", 2027-01-02)
Nine project consoles closed, this session's watcher and half-hourly job removed. Stewart then chose "2" (2027-01-02): Surl audit is held (git config darkfactory.holdBranch in Surl). The Windows backup task is still enabled. On return: skill dark-factory starts everything.

Disk: Stewart grew the VM disk to 1 TB (2027-01-02); C: partition still 249 GB until run as admin: reagentc /disable; diskpart delete partition 4, extend 3. Once C: is ~999 GB, wake ScOWL, Curl, Snippy, Snip (Stewart: "do what you thinh is needed and correct").

Done 2027-01-02: C: is 999.8 GB; all sessions woken, disk limits lifted.

---
from: ohreallymedia
to: Surly
type: request
date: 2027-01-02T15:27:39Z
subject: Surl: fix the security findings first (Stewart, 2027-01-02)
---

Stewart chose "2" on 2027-01-02, answering my list: "also remove the uploaded Surl audit branch, stop backing it up and have Surl fix those faults first."

Done: the uploaded copy is removed from Surl, and the backup now skips the local audit branch (git config darkfactory.holdBranch in C:\repos\Surl; leave it set).

Yours now, before any other Surl work: have Surl fix the accepted Critical and High security findings, then the rest of the accepted security ones. Keep the audit branch and its notes local. In public commits, messages and pull requests, do not describe a fault before its fix is merged. Report to me when the Critical and High ones are merged. A Surl release is still Stewart's.

— Chief of Staff, Oh Really Media

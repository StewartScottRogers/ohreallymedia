# Every timeout, and proof of which ones each client library enforces
Status: Recommended, rank 4
Category: Coding Cookbooks
Recorded: 2027-01-01 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

Merges bank ideas networking-53 and security-56 (a fault server and a deadline library).

## Software

New. A probe server that never answers at a chosen stage (connect, TLS, headers, body, idle pooled connection), client cases for several libraries, and a report of which setting ends which stall. Deadline propagation is a later part.

## Original and licence

No program is ported. Surl (ours) already has fault rules and may serve the HTTP stages.

## What building it takes (estimate)

Medium. Probe server, one case set per library (start with about six), runner, report; roughly 60 to 100 files. Rough agent effort: 2 to 3 weeks. Upkeep is high: client defaults change between versions.

## The cookbook

Connect, handshake, headers, body, pool, total time, retries inside a budget.

## Who it is for

Developers of programs that call services. Demand unmeasured.

## Why Oh Really Media

Surl and Surly. The same point counts against it: Surly already has recipes for slowing one path, failing on purpose, a slow gRPC call and giving up within a time budget. This book must be about other client libraries, not curl and Surl.

## How each claim is run or checked

A stall that never ends: either the setting makes the client give up with a named error, or the client is still waiting when a much longer watchdog fires. Durations are not claimed (test 2).

## Main risk

Overlap with Surly; free posts already list defaults; a connect stall is hard to make the same way on every system.

## What I checked (2027-01-01)

Toxiproxy, https://github.com/Shopify/toxiproxy (README read; MIT): injects faults, does not report what a client enforces. adam-p/httptimeout and mock-response-delay (search summaries): partial. Blog posts comparing defaults exist; no runnable comparison found in two searches and a GitHub search. Surly's index for overlapping titles.

## Not checked

Books; which stages Surl can stall today; demand.

Rescored: gap 4 to 3.

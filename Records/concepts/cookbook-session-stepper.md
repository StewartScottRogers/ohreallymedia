# A session stepper for several databases, and database concurrency bugs made to happen and fixed
Status: Recommended, rank 3
Category: Coding Cookbooks
Recorded: 2026-12-31, revised 2027-01-01 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

Checked again 2027-01-01; moved from rank 2 to rank 3.

## Software

Port. PostgreSQL's isolationtester (step several sessions in a written order), rewritten to run against PostgreSQL, MySQL, MariaDB, SQL Server and later others.

## Original and licence

https://github.com/postgres/postgres/tree/master/src/test/isolation . PostgreSQL Licence (COPYRIGHT file read 2027-01-01): use, copy, modify and distribute for any purpose if the notice stays. A port is allowed. Hermitage cases (https://github.com/ept/hermitage) were recorded on 2026-12-31 as CC BY 4.0 from its README; reuse with credit.

## What building it takes (estimate)

Medium to large. The original is about 30 KB of C plus a small grammar (9 KB), with 146 spec files. Ours: spec parser, scheduler, one adapter per engine with its way of seeing that a session is blocked, reporter, command line; roughly 50 to 90 source files. Rough agent effort: 3 to 5 weeks for four engines. The original asks the PostgreSQL server whether a session is blocked; each other engine needs its own answer.

## What people get that they do not have now

One spec file that runs on several engines, decides "blocked" by asking the engine rather than by waiting, and shows where engines differ.

## The cookbook

Lost update, double booking, write skew, deadlock, two workers taking one job: each made to happen, then fixed. Outline: `outlines/session-stepper.md`.

## Who it is for

Application developers whose code is right with one user and wrong with several. Demand unmeasured.

## Why Oh Really Media

ScOWL-Nest already starts loaded throwaway copies of eight engines.

## How each claim is run or checked

Forced step order; assert rows, errors and which step blocked.

## Main risk

Rivals are near. A newer tool, Monastery, scripts sessions against PostgreSQL, MySQL and MariaDB with plug-ins for others. If its code is open and maintained, ours must be clearly better on blocking and on SQL Server.

## What I checked (2027-01-01)

- Monastery, https://afadeev.substack.com/p/rechecking-sql-isolation-behavior (page read): no repository link, language or licence given; it waits 300 ms between steps. No repository found by GitHub search.
- isolab, https://github.com/Dan9el8/isolab (PyPI description read; MIT): forced interleavings and anomaly scenarios, PostgreSQL only. New to us.
- Hermitage README: hand-run cases for eight databases, not a runner.
- frodo (MIT, last pushed 2020): checks isolation from random histories; a different job.
- MySQL's own mysqltest has several connections with send and reap (from general knowledge; the page fetched did not show it). It is MySQL only.

## Not checked

Monastery's code; how each engine reports a blocked session; demand.

## Registry search 2027-01-01

NuGet, npm, crates.io and GitHub searched for "isolation tester sessions": nothing relevant. The wording was narrow, so this adds little. Standing unchanged, rank 3.

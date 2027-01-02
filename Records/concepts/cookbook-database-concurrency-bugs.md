# Database concurrency bugs, made to happen and fixed
Status: Rejected
Category: Coding Cookbooks

Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Rank 1 of the second batch. Working description, not a title; names are Stewart's.

## Re-screened 2026-12-31: no software of ours

No software of ours. Fails test 0 in `criteria.md` (Stewart's rule of 2026-12-31). Status before: Recommended. The record below is kept as history.
Carried into a software-plus-book concept: `cookbook-session-stepper.md` (see its status there).

## Concept

Each recipe makes one bug happen on purpose with two or more sessions in a fixed order (lost update, double booking, write skew, deadlock, two workers taking one job), then fixes it and runs it again. Each prints what every engine did.

## Who it is for

Application developers whose code is correct with one user and wrong with several.

## Why Oh Really Media

ScOWL-Nest starts throwaway loaded copies of eight engines, including an airline booking dataset (ScOWL-Nest README).

## How each claim is run or checked

A driver runs the sessions step by step and asserts the final rows, the error raised, or that a session blocked. Ordering is forced, not left to timing. SQLite and DuckDB behave differently from the servers, and that is recorded, not hidden.

## What it needs

A small session-stepping driver, Docker in CI, an author who knows locking well, and licence checks for Oracle and SQL Server results. Effort: medium to large. An outline and a three-recipe trial on PostgreSQL, MySQL and SQL Server come first.

## Main risk

Hermitage, a free repository (CC BY 4.0) by Martin Kleppmann, already tests isolation anomalies on PostgreSQL, MySQL, Oracle, SQL Server and others, run by hand: https://github.com/ept/hermitage . Ours must be about application bugs and their fixes, checked automatically, or it adds too little. It also shares its harness with cookbook-one-sql-question-on-eight-engines.md; do one of the two first.

## What I checked

ScOWL-Nest README and folders; the Hermitage page; two web searches. Seen: Apress books on locking for one engine each, https://link.springer.com/book/10.1007/978-1-4842-6652-6 (MySQL) and https://link.springer.com/book/10.1007/978-1-4842-6425-6 (Oracle). No cross-engine recipe book appeared, which is not proof there is none.

## Not checked

Contents of the books; demand; whether the Nest images allow the concurrent sessions needed.

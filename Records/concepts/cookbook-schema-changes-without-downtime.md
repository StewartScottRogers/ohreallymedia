# Changing a live database schema without stopping it
Status: Rejected
Category: Coding Cookbooks

Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Rank 4 of the second batch. Working description, not a title; names are Stewart's.

## Re-screened 2026-12-31: no software of ours

No software of ours. Fails test 0 in `criteria.md` (Stewart's rule of 2026-12-31). Status before: Recommended. The record below is kept as history.
Carried into a software-plus-book concept: `cookbook-schema-change-port.md` (see its status there).

## Concept

Recipes for adding, renaming, splitting and constraining columns and indexes while old and new code keep working, showing on each engine which step blocks readers or writers.

## Who it is for

Back-end developers and database owners who deploy while the system is in use.

## Why Oh Really Media

ScOWL-Nest gives loaded databases on eight engines, up to about 11 million rows in the airline dataset (ScOWL-Nest README).

## How each claim is run or checked

While the change runs, a second session reads and writes; the check asserts blocked or not blocked, and that old and new queries return the recorded rows. Claims about speed at production size are not made.

## What it needs

The session driver from the concurrency concept; Docker in CI. Effort: large.

## Main risk

Blocking differs by engine version, so it needs constant upkeep. Existing help: High Performance PostgreSQL for Rails (Atkinson, Pragmatic, 2024) has a chapter on it, and pgroll automates it for PostgreSQL, https://github.com/xataio/pgroll .

## What I checked

ScOWL-Nest README; one web search (mostly articles; no dedicated book appeared).

## Not checked

Contents of the Pragmatic book; other books; whether the data is large enough to show blocking; demand.

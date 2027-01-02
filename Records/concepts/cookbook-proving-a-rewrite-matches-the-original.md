# Proving that a rewrite behaves like the original
Status: Rejected
Category: Coding Cookbooks

Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

## Re-screened 2026-12-31: no software of ours

No software of ours. Fails test 0 in `criteria.md` (Stewart's rule of 2026-12-31). Status before: Recommended, rank 1. The record below is kept as history.
Carried into a software-plus-book concept: `cookbook-rewrite-proof-tool.md` (see its status there).

## Concept
Recipes for porting or rewriting a command-line program, often with coding agents, and showing that the new one behaves like the old: run both on the same fixture, compare bytes, exit codes and file changes, handle what legitimately differs (paths, time, ordering, platform), pin the original's version.

## Who it is for
Developers and leads who are porting or replacing a program and have to show that nothing changed. Agents doing the porting.

## Why Oh Really Media
The company has done this: Curl is a C# port of curl, and Snip ports ten tools. Curl has `Conformance/Differential` projects; Snip has a differential harness that runs both programs as child processes on fresh fixtures and compares bytes (Snip ADR-0008), with pinned upstream binaries (ADR-0015). The recipes can use real divergences from that history, if Stewart allows it.

## How each claim is run or checked
Each recipe holds a small original, a rewrite with and without a planted difference, and the comparison. CI runs it and asserts that the harness reports exactly the named difference, or none. Recipes about real tools download a pinned original binary and compare. Claims about how agents behave are not made as recipes.

## What it needs
A small harness that a reader can copy (not Snip's internals), the existing recipe format and site build, a chapter list, the lessons mined from Curl's and Snip's histories, and a check of each original program's licence for quoting its output. Effort: medium.

## Main risk
Readers may see it as a testing technique that free articles already cover, too thin for a book. Test: draft the chapter list from real divergences; if there are not enough distinct problems, make it a part of a porting book or drop it.

## What I checked
- catalog.json: no existing book is about porting or differential testing.
- Snip ADR-0008 and the Curl and Snip directory listings.
- One web search, 2026-12-31: found articles and a vendor guide, no book on it. https://claude.com/blog/ai-code-migration (diffing a port against the original), https://www.freecodecamp.org/news/differential-testing-legacy-migration/ . That article also points to Michael Feathers, Working Effectively with Legacy Code, for capturing current behaviour.

## Not checked
Publishers' catalogues one by one; demand; sales; how many distinct divergences the histories hold; whether the Curl harness runs today; licences.

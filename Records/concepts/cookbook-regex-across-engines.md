# Regular expressions that behave differently between engines
Status: Rejected
Category: Coding Cookbooks

Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Rank 2 of the second batch. Working description, not a title; names are Stewart's.

## Re-screened 2026-12-31: no software of ours

No software of ours. Fails test 0 in `criteria.md` (Stewart's rule of 2026-12-31). Status before: Recommended. The record below is kept as history.
Carried into a software-plus-book concept: `cookbook-regex-compare-tool.md` (see its status there).

## Concept

Task recipes (dates, paths, logs, names) where the same pattern is run on .NET, Python, JavaScript, Java, Go, Rust, PCRE2 and grep, showing what each matches, where they disagree, a form that agrees, and which patterns can run away on backtracking engines.

## Who it is for

Developers who move patterns between languages and tools, and agents that write patterns.

## Why Oh Really Media

Snip had to reproduce Go and Rust regular expression behaviour on .NET: Snip/Shared/GoRegex, RustRegex and DotNetRegex, each with unit tests.

## How each claim is run or checked

One table of pattern, input and expected matches per engine; CI runs every engine at a pinned version and fails on any difference. Runaway cases are asserted as step or time limits being hit, with wide margins.

## What it needs

Small runners for each engine; the lessons mined from the three Snip libraries, if Stewart allows it. Effort: medium.

## Main risk

Regular Expressions Cookbook, 2nd ed., Goyvaerts and Levithan, O'Reilly, 2012, already compares seven flavours: https://www.oreilly.com/library/view/regular-expressions-cookbook/9781449327453/ . Ours differs by Go, Rust, current versions and every result checked by a build. That may not be enough.

## What I checked

Snip folder listings; two web searches; a 2019 study reports that some patterns change meaning between languages, https://par.nsf.gov/servlets/purl/10105728 (search summary only).

## Not checked

Whether the Snip tests contain reusable differences; online testers; other books; demand.

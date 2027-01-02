# Flaky tests: make them fail on demand, then fix them
Status: Rejected
Category: Coding Cookbooks

Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Rank 3 of the second batch. Working description, not a title; names are Stewart's.

## Re-screened 2026-12-31: no software of ours

No software of ours. Fails test 0 in `criteria.md` (Stewart's rule of 2026-12-31). Status before: Recommended. The record below is kept as history.
Carried into a software-plus-book concept: `cookbook-faketime-port.md` (see its status there).

## Concept

Each recipe holds a test that fails only sometimes (order, shared files, clock, port, locale, race), a switch that makes it fail every time, and the fix.

## Who it is for

Developers and team leads whose builds fail and then pass on retry; people letting agents work behind test gates.

## Why Oh Really Media

Moderate. The company's books and factories depend on checks that run unattended on several systems (Surly and Snippy verify.yml run Linux, macOS and Windows). I have not yet found recorded flaky failures to quote.

## How each claim is run or checked

With the switch on, the broken test must fail every run; after the fix it must pass many repeats with order, clock and seed varied.

## What it needs

Recipes in two or three languages; a search of task files and CI logs for real cases. Effort: medium.

## Main risk

Free research papers and vendor guides cover the causes well (for example https://buildkite.com/blog/fixing-flaky-tests , https://gradle.com/resources/ebooks-and-whitepapers/flaky-tests/). Readers may not pay for it.

## What I checked

Two web searches: a free Gradle ebook, papers and articles; no commercial recipe book appeared, which is not proof there is none. Surly and Snippy workflow files.

## Not checked

Publishers' catalogues; contents of the Gradle ebook; demand.

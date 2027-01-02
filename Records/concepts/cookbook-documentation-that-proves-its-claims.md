# Documentation whose examples prove its claims
Status: Rejected
Category: Coding Cookbooks

Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

## Re-screened 2026-12-31: no software of ours

No software of ours. Fails test 0 in `criteria.md` (Stewart's rule of 2026-12-31). Status before: Held, rank 5 overall (needs Stewart's decision on sharing the method). The record below is kept as history.
Carried into a software-plus-book concept: `cookbook-script-tests-port.md` (see its status there).

## Concept
Recipes for building what Oh Really Media builds: examples that run in CI, claims printed beside observed results, one source rendered for people and as JSON and llms.txt for agents.

## Who it is for
Maintainers of command-line tools and libraries, and technical writers on them.

## Why Oh Really Media
It is the company's own method, visible in Surly, Snippy and ScOWLy.

## How each claim is run or checked
Each recipe is a small project whose build fails when an example's output stops matching. Claims that agents answer better from such files cannot be checked this way and are left out.

## What it needs
A small standalone tool extracted from the book build. Stewart's decision whether to publish the method. Effort: medium.

## Main risk
The idea has old, free forms (Python doctest, Rust documentation tests; https://docs.python.org/3/library/doctest.html), and it gives away what distinguishes the company's books. Held until Stewart says whether the method is to be shared.

## What I checked
catalog.json; one web search for book-length treatments (found chapters, no whole book in the results).

## Not checked
Publishers' catalogues; documentation tools and their manuals; demand.

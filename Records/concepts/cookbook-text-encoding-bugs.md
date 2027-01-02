# Text encoding bugs: from garbled characters to a fix
Status: Rejected
Category: Coding Cookbooks

Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Outside the top 5. Working description, not a title; names are Stewart's.

## Re-screened 2026-12-31: no software of ours

No software of ours. Fails test 0 in `criteria.md` (Stewart's rule of 2026-12-31). Status before: Held. The record below is kept as history.
Carried into a software-plus-book concept: `cookbook-mojibake-repair-port.md` (see its status there).

## Concept

Recipes that damage text on purpose (wrong code page, BOM, normalisation, case rules, byte versus character length, database collation) and repair or prevent it.

## Who it is for

Developers moving text between files, programs, operating systems and databases.

## Why Oh Really Media

Some: Snip compares program output byte for byte, and ScOWL-Nest has a dataset of hard names. I have not mined either for encoding cases.

## How each claim is run or checked

Assert exact bytes before and after on three operating systems.

## What it needs

Effort: medium.

## Main risk

Good free explanations exist (https://tonsky.me/blog/unicode/) and Unicode Demystified (Gillam) is established. Held until a search of Snip and Surly history shows enough real cases.

## What I checked

One web search.

## Not checked

Contents of rivals; newer books; demand.

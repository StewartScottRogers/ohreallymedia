# What happened when AI agents built the software: a case history

Status: Recommended, rank 6
Recorded: 2026-12-31 by the Publishing Business Development Manager. Working description, not a title; names are Stewart's.

## Concept
A short, plain account of real dark factories: what was built, what broke, what was parked, what the person still had to decide, what the records show. Not a how-to; that is `cookbook-running-unattended-agents.md`.

## Who it is for
Engineering leads and technical managers deciding whether to let agents work unattended.

## Why Oh Really Media
The evidence is its own and on disk. Commits counted in local checkouts on 2026-12-31: Curl 25,837 (first 2026-09-25), Surl 10,726 (2026-09-28), Snip 2,946 (2026-12-16), ScOWL 72 (2026-12-26). A commit count shows activity, not quality. Also task boards, messages between repositories and history films.

## How claims are checked
Each factual claim cites a commit, task file or log a reader can open. A claim about a private record is left out. Lessons are labelled as this company's experience, not a general result.

## What it needs
Stewart's decision on what may be shown (including failures); someone to read the history and select incidents; a review for private material. Effort: medium.

## Main risk
It dates fast, and it can read as company promotion. Three months of history (Curl's first commit to today) is short.

## Rivals checked
One web search for a "dark factory" book found essays, blogs and curated lists, no book by that name (not proof none exists), e.g. https://aipatternbook.com/dark-factory . One search for books on agentic software engineering found titles from Packt, Springer and self-publishers: https://link.springer.com/book/9783032467829 , https://www.packtpub.com/en-us/product/agentic-software-engineering-9781809314963?type=print . The Editor saw two "software factory" books (see the cookbook file). Contents of none read.

## Not checked
Demand; what the logs actually contain; how much of the history is fit to publish.

Rank note (2026-12-31, Cookbook Acquisitions Editor): moved from 3 to 6 when the cookbooks were re-ranked. The new software rule applies to cookbooks only; its place among books is the Publishing Business Development Manager's to change.

## Update 2027-01-01 (Publishing Business Development Manager)

### Evidence recounted
- Commits in local checkouts on 2027-01-01: Curl 25,846, Surl 10,750, Snip 3,536, ScOWL 132, ScOWL-Nest 57, ScOWL-Wisdom 43. All six repositories are public (checked with `gh repo view`), so a reader can open the records.
- Curl `Gap/Findings/`: 161 finding files besides the template; 160 carry the status closed, 56 are marked as regressions, and 114 are in the area "behaviour". A finding is a recorded difference from the original, not a measure of quality.
- Curl has 1,909 files under `Documentation/Planning/Decisions/` and 1,339 under `Audit/`; Snip 459 and 116; Surl 255 and 19 (file counts, contents not read).

### Narrowing
Build the account around defects: what agents got wrong, how it was caught, and what the check was. That gives every chapter a record to cite and makes it less like company promotion.

### Outline to first-level headings (test 8)
1. What was asked for, and what "done" was taken to mean
2. The checks: comparing with the original
3. Differences that were found (from the finding records)
4. Things that broke again (the regressions)
5. Decisions written down, and decisions left to the person
6. When the factory stopped: parked and blocked work
7. What the records cannot show

Test before writing: three finding records told in full (for example GF-0002, connection reuse, whose record gives evidence, cause and re-measurements). If they do not make readable accounts, drop the book.

### Rivals checked again
One more web search, for a book cataloguing defects in agent-written code: papers and blogs (for example https://arxiv.org/html/2603.06847 ), no book seen. Contents not read; not proof none exists.

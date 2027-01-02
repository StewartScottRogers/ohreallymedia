# A side-by-side runner, and how to prove a rewrite behaves like the original
Status: Held
Category: Coding Cookbooks
Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

## Held 2027-01-01 (was rank 1)

The rival check that was missing is done, and most of the promise exists. behave, https://github.com/emirmrkaljevic/behave (README and usage page read; MIT; version 0.1), records a command's output, exit code, files written, permissions and times, replays them against another program, and has built-in normalisers; its author reports using it on real rewrites. Scrut (MIT, README read) tests a command against written expectations. difftest (MIT, README read) runs two programs side by side on output and exit code only.

What was not seen in behave: a list of accepted differences that fails when a line goes stale, and expected differences per platform. That is too little to justify a new tool and book.

Would revive it: a need from our own ports that behave cannot meet, shown by trying behave on one Curl or Snip case. The outline's 25 problems remain good material. Related bank ideas testing-15 and formats-113 are held with it.

## Software

New. A small command-line tool that runs the old and the new program on the same fixture and reports every difference a script can see: output bytes, exit code and files written.

## Original and licence

No program is ported. The starting material is our own: the differential harnesses in Snip (public, MIT) and Curl (public; its licence file is our copyright notice, full terms not read). Nearest existing tools, all MIT by GitHub's licence field: scrut https://github.com/facebookincubator/scrut , behave https://github.com/emirmrkaljevic/behave , difftest https://github.com/nalediym/difftest .

## What building it takes

Small to medium: lift the comparison, fixture and pinned-version parts out of Snip into a standalone tool that needs no Snip project; add normalising rules; three operating systems.

## What people get that they do not have now

One tool that compares two live programs, including the files they leave behind, with a declared list of accepted differences. Whether the three nearest tools already do all of this has not been checked.

## The cookbook

Recipes for porting or replacing a command-line program and showing nothing changed. The outline (25 recipes) is `outlines/rewrite-proof-tool.md`.

## Who it is for

Developers and agents replacing a program whose users' scripts must not notice. Demand unmeasured.

## Why Oh Really Media

We did this twice: Curl ports curl, Snip ports ten tools, and both keep differential harnesses.

## How each claim is run or checked

Each recipe has an original, a rewrite and a planted difference; CI asserts the tool reports exactly that difference.

## Main risk

Small tools for this already exist, and free articles cover the technique. Readers may see one article, not a book.

## What I checked

GitHub licence fields for Snip's neighbours above; Snip's LICENSE.txt; one web search on 2026-12-31. The earlier outline.

## Not checked

What scrut, behave and difftest do beyond their descriptions; whether the harness separates cleanly from Snip; demand.

## Outline finished 2027-01-01

`outlines/rewrite-proof-tool.md` now describes our runner and what behave was and was not seen to do. Still Held.

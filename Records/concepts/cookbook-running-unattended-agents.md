# Running unattended coding agents in lanes
Status: Rejected
Category: Coding Cookbooks

Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

## Re-screened 2026-12-31: no software of ours

No software of ours. Fails test 0 in `criteria.md` (Stewart's rule of 2026-12-31). Status before: Recommended, rank 2. The record below is kept as history.
Carried into a software-plus-book concept: `cookbook-agent-task-board.md` (see its status there).

## Concept
Problem and solution recipes for running coding agents with nobody watching: a task board in files, claiming a task so two agents do not take it, gates a task must pass, parking after repeated failure, a separate reviewer run, messages between repositories, keeping a checkout current, recording decisions instead of asking.

## Who it is for
Developers who already use a coding agent interactively and want to leave several running.

## Why Oh Really Media
It runs such factories (Curl, Surl, Snip, ScOWL, ScOWL-Nest and the book repositories), shows them on its website, and has the parts in files: `Surly/Factory` (factory.py, Policy, tasks), `Curl/DarkFactory` scripts, `Messages/messages.sh`. A reader can inspect the working example. This also absorbs the concept of agents sharing git repositories.

## How each claim is run or checked
The mechanisms are deterministic and can be run with a stub agent (a script that succeeds, fails or hangs): two lanes race for one task against a local bare git repository and one wins; a failing gate returns the task; a second failure parks it; a message arrives. Claims about what a model will do cannot be checked and must not be claims. Recipes that call a real agent are marked unverified.

## What it needs
A small factory written for readers, independent of any one agent product; recipes on Linux, macOS and Windows; Stewart's decision on how much of the factories to show. Effort: medium to large, as agent tools change quickly.

## Main risk
A new and crowding shelf that dates fast. Seen on 2026-12-31: Building the Agentic Software Factory (Stemmildt and Merced, Packt, listed for late 2026; https://www.hackersandwizards.dev/book/) and The AI Software Factory on Leanpub (https://leanpub.com/theaisoftwarefactory). The difference offered is recipes that run; the Packt page does not say whether its examples are checked.

## What I checked
The files named above (listings, Surly's Factory/README.md, Messages/README.md); catalog.json (the site has a factory tour, no book); one extended web search; the Packt authors' page.

## Not checked
The contents of either rival book; demand; whether factory.py and the DarkFactory scripts run outside this computer.

# Consolidation plan (2027-01-01)

Asked by Stewart: "I need to manage the repo proliferation complexity", then "write a short consolidation plan first".
Nothing here is done until Stewart says so.

## Now: 14 active repositories
Publisher 1, books 3, programs 4, ScOWL support 2, Jig 4. Each has its own session, message branch, checks and rules,
so each one costs memory and attention.

## Proposed: 10
| Merge | Into | Saves | Why it is easy or hard |
|---|---|---|---|
| AgentJiggy.Claude | AgentJig.Claude, folder `Handbook/` | 1 | Easy: no releases, all Apache 2.0, days old. A chapter then changes with its tool |
| AgentJiggy.Herdr | AgentJig.Herdr, folder `Handbook/` | 1 | Same |
| ScOWL-Wisdom | ScOWL, folder `Wisdom/` | 1 | Fairly easy: no releases, MIT like ScOWL |
| ScOWL-Nest | ScOWL, folder `Nest/` | 1 | Harder: 3 releases, its own release and weekly checks |

## Keep separate
- **The four programs** (Surl, Curl, Snip, ScOWL). Releases and packages are tied to the repository, and the histories
  are large.
- **The three books.** Each has its own web address, and outside links point at them.
- **ohreallymedia.** A push to it deploys the company site.

## What each merge breaks, and has to be fixed in the same change
- Checks: GitHub runs workflows only from the top folder, so the moved ones are rewritten to work from a subfolder.
- Task boards: two boards become one; task numbers that collide are renumbered.
- Rule files: two `CLAUDE.md` files become one. The stricter rule wins where they differ.
- Messages: the repository is taken out of every copy of `Messages/README.md` and out of
  `site/messages/repositories.json`, which recovery also reads.
- Website: org chart, factory tour, book pages and live boards point at the new places.
- Web pages of the old repository: they stop being updated. Move each board first, then archive.
- Licences: each handbook has its own `LICENSE.txt` and `LICENSE-CODE.txt`, unlike its tool's `LICENSE`. They move with
  the folder unchanged, and the top README says which covers what. Any change of wording is Stewart's.
- History comes along (as with `Records/`). The old repository is archived, not deleted, so old links still open.

## Order
One at a time, each finished and checked before the next, with its sessions closed during the move.
1. Herdr pair. 2. Claude pair. 3. ScOWL-Wisdom. 4. ScOWL-Nest, after its next release.

## Further, not advised now
- One Jig repository instead of two (9 in all): it needs a name, which is Stewart's, and mixes two host programs.
- A book and its program in one repository: breaks the book's address or the program's releases.

## Not repositories
The `.scratch`, `.lanes`, `.audit`, `.logs` and `.gap` folders in `C:\repos` are working folders. They could go under
one `C:\repos\_work\` folder; that means changing the factory scripts that make them.

## Needs Stewart
Starting it (it archives public repositories), and any change to the engineers' titles. Proposed: no title changes;
one session in the merged repository carries both.

## Approved

Stewart, 2027-01-01: "approve data-2 and the Snip exception, and do all four merges".

Stewart, 2027-01-01, later: "finish merge 2, tidy up, then stop before the ScOWL merges". Merges 3 and 4 wait for Stewart.

Stewart, 2027-01-01, later: "Just complete all the merges". Merges 3 and 4 go now; 4 no longer waits for a release.

## Done
All four merges finished 2027-01-02: 10 repositories. ScOWL still downloads datasets from releases on the archived ScOWL-Nest, so that repository must not be deleted.

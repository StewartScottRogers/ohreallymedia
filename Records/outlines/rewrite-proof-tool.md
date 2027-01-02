# Outline: Proving that a rewrite behaves like the original

Written 2026-12-31, finished 2027-01-01 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.
Concept: `concepts/cookbook-rewrite-proof-tool.md`. This starts no book and no repository.

## Verdict: outline complete; do not start (concept held)

The subject has enough distinct problems: 25 recipes, each resting on something in Curl or Snip. The software does not
justify itself. behave (https://github.com/emirmrkaljevic/behave) already records and replays a command with its files,
so a new runner would have little that users lack. Scope if revived: command-line programs, compared from outside.

## The software the book would be about

New: a side-by-side runner. It runs the old and the new program on the same input and reports every difference a script
can see. Size, estimated: small to medium. Nothing of it exists.

| Part | What the runner must do beyond running both programs | behave, from its README and usage page |
|---|---|---|
| 1 | Fresh fixtures, compare output, exit code and files, refuse a wrong version of the original | Output, exit code and files seen; version pinning not seen |
| 2 | Normalising rules, fixed order, bounded repeats, pipes, terminal screens | Normalisers seen; the rest not seen |
| 3 | Bytes, line endings, sorting, numbers, seeds | Not checked |
| 4 | Expected differences per platform and per build, listed upstream defects | Not seen |
| 5 | Planted differences, "nothing compared" fails, a stale known-difference line fails, a ratchet | Stale-line failure not seen |

"Not seen" is not "absent": behave was read, not run. Where the recipes below say harness, read this runner.

## Who it is for

A developer or lead who is replacing a command-line program (new language, new library, new owner, often with coding agents)
and has to show that users' scripts will not notice. A second reader: the agent doing the port.
Demand is unmeasured.

## What the reader can do afterwards

- Run the old and new program on the same input and compare everything a script can see.
- Tell a real difference from noise, without hiding real ones.
- Decide which differences to fix, which to keep, and write down why.
- Show that the check itself can fail.
- Keep the proof true when the original releases a new version.

## Parts and recipes

Every recipe needs a small original, a rewrite, and a planted difference that CI must report by name.
**None of these examples exist yet. No copyable harness exists yet.** "Draws on" is real material that was found, not finished text.

Paths: `S/` is `C:\repos\Snip\`, `C/` is `C:\repos\Curl\`. ADRs are in `Documentation\Planning\Decisions\` of each.
`H/` is `S/Conformance/Harness/Snip.Conformance.UnitLibrary/`.
`N/` is `C/Conformance/Differential/Curl.Conformance.Differential.UnitLibrary/`.

### Part 1. Run both, side by side

| # | Problem | Claim a program checks | Draws on |
|---|---|---|---|
| 1 | "Looks the same" is not a test | Exit code, stdout and stderr match byte for byte; a missing final newline is reported | H/ProcessResultComparer.cs; S ADR-0008 |
| 2 | One run changes the files the next one sees | Each program gets a fresh copy at the same path, with fixed timestamps | H/FixtureTreeBuilder.cs, DifferentialHarness.cs |
| 3 | The output matches but the files do not | The two folders left behind are compared: contents and links | H/WrittenFiles.cs; N/DifferentialComparer.cs |
| 4 | You compared with the wrong version | A wrong version or changed download hash is refused; a missing one is "inconclusive", never "pass" | S/UpstreamVersions.json, ADR-0015; C/Documentation/Wiki/Differential-Testing.md |
| 5 | The user's own settings leak into the run | A config file planted in the home folder changes neither result | S/Conformance/Ripgrep (RipgrepComparer.cs) |

### Part 2. Make the comparison fair

| # | Problem | Claim | Draws on |
|---|---|---|---|
| 6 | Times, ports, random IDs and paths differ every run | Named rewrites make two runs equal, and a planted real difference still shows | N/DifferentialOutputNormaliser.cs |
| 7 | Parallel work prints in any order | With order forced or compared as measured, 100 runs agree | RipgrepComparer.cs (`--sort path`); C ADR-0768 |
| 8 | The original sometimes fails for its own reasons | Only a run recognised as "no answer" is repeated, a fixed number of times | H/DifferentialCase.cs (`UpstreamGaveNoAnswer`) |
| 9 | Behaviour differs when output goes to a pipe that closes | Both exit the same way when the reader stops early | S ADR-0192 |
| 10 | The program draws a screen | Two pseudo-terminals give the same cells after the same keys | S ADR-0310 |

### Part 3. Where the new language behaves differently

| # | Problem | Claim | Draws on |
|---|---|---|---|
| 11 | Line endings | CR LF and LF are told apart on each platform | C/Gap/Findings/GF-0023; S ADR-0382 |
| 12 | Bytes that are not valid text | A file name or input byte survives unchanged | S ADR-0297; C ADR-0912 |
| 13 | Two regular expression engines | A table of patterns: each is accepted or refused, and matches, as before | S ADR-0031, ADR-0029 |
| 14 | Sorting ties | Equal items come out in the original's order | S ADR-0103, ADR-0057 |
| 15 | Maths differs in the last digit | The exact digits match, or the difference is listed with its size | S ADR-0106, ADR-0407 |
| 16 | A seed gives different random numbers | The same seed gives the same sequence | S ADR-0243 |

### Part 4. When "the original" is not one thing

| # | Problem | Claim | Draws on |
|---|---|---|---|
| 17 | The original answers differently on each system | Expected results are recorded per platform | S ADR-0211 (supersedes the Windows-only answer of ADR-0152) |
| 18 | Two builds of one version disagree | The difference is pinned to a named feature of the build | C ADR-1634; N/ReferenceBuildLimitation.cs |
| 19 | The original is wrong | A listed defect is allowed; the same difference unlisted fails | C/Documentation/Known-Upstream-Curl-Defects.md, ADR-1611 |
| 20 | There is no binary to run | Expected text is tied to source lines or a container build, and marked as not measured until it is | S ADR-0032, ADR-0066, ADR-0195 |

### Part 5. Prove the proof, and keep it true

| # | Problem | Claim | Draws on |
|---|---|---|---|
| 21 | A harness that cannot fail proves nothing | Each planted difference is reported; "green" with nothing compared fails the build | S ADR-0015 (a green job can hold failed comparisons; runners without binaries are inconclusive) |
| 22 | Tiny differences bury the real ones | Every difference is either fixed or one line in a known list; a stale or missing line fails | S ADR-0395; S/Conformance/Harness/Snip.Conformance.UnitTests/KnownDifferences.txt |
| 23 | The original has its own test suite | Its cases run as data against both | C ADR-0013, ADR-0810 |
| 24 | What passed yesterday breaks today | The list of passing cases can only grow | C ADR-0689 |
| 25 | The original ships a new release | The new version is measured and the changes listed | C/Gap/README.md |

## Material that exists, and material that does not

Found and read:
- Both harnesses (C and S), in C#. S has differential test projects for ripgrep, jq and others.
- 20 curl defects that Curl deliberately does not copy, in one table.
- 355 lines in Snip's known-differences list; 162 files in Curl's gap findings (counted 2027-01-01).
- Both repositories are public on GitHub (checked 2026-12-31). Snip is MIT. Curl has its own curl-style notice.

Read only in part: several ADRs above were read for their opening sections only. ADR-0013, ADR-0066 and ADR-0195 especially need a full read before writing.

Does not exist, or not shown:
- The runner, or any small harness a reader can copy. Snip's is tied to Snip.
- All 25 self-contained examples.
- Recipe 21's "fail when nothing was compared" and recipe 22's "stale line fails": a text search of Snip's harness code on 2027-01-01
  found neither. `KnownDifferences.txt` is cited in test comments; no code that reads it was found. Both would be new work.
- Whether either harness passes today was not run. Snip's latest "Integration tests" workflow on GitHub shows success (2026-12-31); by S ADR-0015 that alone does not show every comparison passed. Curl's differential tests run on demand (C ADR-0782).
- No licence check for quoting the originals' output in a book.
- `C:\repos\Snippy` is the Snip cookbook. It was only searched for words, not read; check for overlap.

## Rivals checked

No book found on this exact subject. That is a few web searches, not proof.

| What | How it differs from ours | How checked |
|---|---|---|
| Emily Bache, [Approval Testing by Example](https://leanpub.com/approval-testing-by-example) | One program against its own saved output, Java; page says not yet published | Page read |
| Michael Feathers, *Working Effectively with Legacy Code* ([summary](https://understandlegacycode.com/blog/key-points-of-working-effectively-with-legacy-code/)) | Changing code in place; capturing current behaviour in tests | Search summary only |
| Marianne Bellotti, [Kill It with Fire](https://nostarch.com/kill-it-fire) | Running a modernisation; its page does not mention proving equivalence | Page read, not the book |
| Auren Teklor, [Spec-Driven Refactoring with AI Agents](https://www.amazon.com/spec-driven-refactoring-agents-Regressions-Production/dp/B0HLJD9MXX) | Refactoring production code with agents; the closest in promise | Search summary only; the page did not load |
| [Anthropic on AI code migration](https://claude.com/blog/ai-code-migration) | Free; says build a judge, diff both, show it fails on broken code | Page read |
| [ApprovalTests](https://approvaltests.com/) | Libraries: saved snapshot, not a second program | Page read |
| [trycmd](https://github.com/assert-rs/snapbox/tree/main/crates/trycmd) | Checks commands against written cases, not against an original | Page read |
| [Scientist](https://github.com/github/scientist) | Compares old and new code paths inside one running Ruby program | Page read |

The free Anthropic post already states the basic idea. Ours has to be the worked cases: parts 2 to 5.

## Size

5 parts, 25 recipes, one short chapter on setting up, and the runner. Each recipe is two tiny programs, a planted
difference and a CI check. Recipes 4, 10, 17, 18 and 25 cost most (downloads, several platforms, terminals).
Upkeep: low for self-contained examples, higher for any that download a real tool.

## Main risks

1. **The tool exists already.** See the verdict.
2. The real cases may not shrink into small examples. Test first: recipes 6, 14 and 19.
3. Readers may think the free advice is enough (run both, diff).
4. Real defects and mistakes would be shown, including claims about curl's behaviour. Each must be re-measured, and Stewart decides what is shown.
5. Upstream releases make statements go stale.

## What would revive it

A need from our own ports that behave cannot meet, shown by trying behave on one Curl or Snip case. Not tried: it means
running third-party code, and nothing is waiting on the answer. Nothing is asked of Stewart.

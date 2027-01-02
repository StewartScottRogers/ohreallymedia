# Rewrite outline finished, idea bank checked, best two, 2027-01-01

Nothing has been started. Demand is unmeasured for both. Sizes are estimates.

## The assignment

The outline for "proving a rewrite behaves like the original" is finished (`outlines/rewrite-proof-tool.md`): 25
recipes about our own runner. The concept stays held, because behave already does much of what the runner would do.

## The best two

### 1. Database roles and grants from what the tests run

- Software: new. A command that records what an application's tests do, writes the smallest grants, and re-runs the tests under them. 2 to 4 weeks of agent work for two engines.
- Reader: developers and database owners whose application connects with far more rights than it uses.
- Why Oh Really Media: ScOWL-Nest (public) already starts loaded throwaway copies of the engines, so every grant can be proved. ScOWL-Nest lists SQLite and DuckDB as files, which have no grants: six engines apply.
- Needs: statement capture, a grant writer per engine, a report. Start with PostgreSQL and SQL Server.
- Main risk: a path the tests miss gives grants too narrow. Stop test: recipe 3 of `outlines/least-privilege-database.md`.
- Checked: NuGet, npm, crates.io, GitHub and the web. Only narrow tools found. PyPI and publishers' catalogues not searched; Oracle's own privilege analysis not read.

### 2. How a command line is split

- Software: new. A command that says which arguments a program will receive from a line in a given shell, and checks itself against the real shell. 1 to 3 weeks of agent work.
- Reader: anyone who builds a command line in a script, a build file, a program or an agent's tool call.
- Why Oh Really Media: now evidenced. Our repositories record six kinds of quoting failure, in Curl, Surl, Snip, Surly and Snippy (list in the concept file).
- Needs: a splitter per shell (add Git Bash to the plan), an argument printer, Windows and Linux runners.
- Main risk: passing a list of arguments avoids much of the problem.
- Checked: new today, winquote (Rust) already builds safe Windows command lines, and a gist prints how three shells split one line. Neither predicts without running, or covers a book's ground. The advantage is smaller than recorded before.

Rank 1 over rank 2: the promise is stronger (a proof by re-running the tests) and nothing found does it. Rank 2 is the
smaller build and the better choice if a quick second line is wanted. Rank 3, database concurrency bugs, stays behind:
Monastery and isolab are close to it.

## Idea bank against what has shipped

A keyword pass over the 1,200 ideas for high scores and likely overlaps, not a reading of each. No bank score changed.

| Bank idea | What of ours it meets | Reading |
|---|---|---|
| formats-32, jq by running it | `snip json` ports jq; Snippy teaches it | Competes with Snippy; do not propose |
| testing-19, Hostile Server; security-56, Timeout | Surl and Surly | Overlap in part, as recorded for timeouts |
| dotnet-46, Clients From Curl; dotnet-47, Hurl for .NET | Curl and Surly | Overlap in subject, different software; check Surly first |
| commandline-32, formats-83, security-7 (archives) | A proposed Snip archive command, not built | Hold until that is decided |
| agents-111, Hooks, Line and Sinker | AgentJig.Claude and its handbook | Belongs to the handbook line, not a cookbook |
| security-71, Disk Full | AgentJig.Claude's disk guard | Different job (makes disks fail; the guard watches space) |

Neither of the best two is overtaken by anything found in what has shipped.

## For the Chief of Staff

The website's shortlist (`site/catalog.json`, `cookbook_shortlist`, formats-63) says a search found no library or book
covering how each shell and Windows split a command line. winquote makes that too strong. Suggested wording for the Web
Developer: "Quoting bugs are constant and dangerous. Libraries quote for some shells; we found no tool that says in
advance how each shell will split a given line."

## For Stewart

Only when a new cookbook is wanted: start rank 1, and under what name. This is already item 3 of the waiting list.

## Learned

- A registry search under one verb misses rivals: "splitting" did not show winquote, "quoting" did. Source: https://github.com/pollenjp/winquote . Added to `concepts/criteria.md`, test 5.
- Our own repositories hold evidence for "why us" that a text search finds in minutes; count it before recommending, not before starting.
- A list of known differences that no code reads can go stale unnoticed (Snip's `KnownDifferences.txt`, by text search).
- No change to the job description proposed.

Cookbook Acquisitions Editor

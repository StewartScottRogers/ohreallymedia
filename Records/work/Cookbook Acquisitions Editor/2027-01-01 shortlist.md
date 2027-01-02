# New cookbooks: verified shortlist, 2027-01-01

Each is our own software plus its book. Demand is unmeasured for all. Sizes are estimates. Nothing has been started.

| Rank | Concept (working description) | Software | Agent effort (estimate) | Main risk |
|---|---|---|---|---|
| 1 | Database roles and grants from what the tests run (`cookbook-least-privilege-database.md`) | New | 2 to 4 weeks for two engines | Tests that miss a path give grants too narrow |
| 2 | How a command line is split (`cookbook-command-line-splitting.md`) | New | 1 to 3 weeks | Passing a list of arguments avoids much of the problem |
| 3 | Concurrency bugs, with a session stepper (`cookbook-session-stepper.md`) | Port of PostgreSQL isolationtester | 3 to 5 weeks | Monastery and others are near |
| 4 | Every timeout (`cookbook-timeouts.md`) | New | 2 to 3 weeks | Overlaps Surly in part |
| 5 | Who is the client, behind proxies (`cookbook-proxy-chain.md`) | New | 2 weeks | Maybe too narrow for a book |

1. Only a young PostgreSQL tool and a statistics-based one were found; proving grants by re-running tests on several engines is ours, and ScOWL-Nest supplies the engines.
2. No cross-shell splitter was found, and every claim is exact and offline.
3. Still distinct if it reads "blocked" from the engine and covers SQL Server.

Outlines with the first three test recipes: `outlines/least-privilege-database.md`, `command-line-splitting.md`, `session-stepper.md`.

## Dropped or demoted

- ftfy port: **rejected**. It exists (Mojibake.NET on NuGet, MIT).
- Side-by-side rewrite runner: **held**, was rank 1. behave already records and replays a command, files included.
- Restore drills: **rejected**. Several open tools exist.
- CSV repair: **rejected**. It competes with Snippy.
- Network errors atlas: **held**. Wide build, hard to make deterministic.
- Task board: **held**. Crowded, dates fast.

## For the Publishing Business Development Manager to pass on

The website's ideas page (`site/catalog.json`, `cookbook_ideas`) still shows the rewrite runner as "Recommended first" and the ftfy port as "Being considered". Both are now wrong. Only the Web Developer changes it. Its shortlist of three bank ideas still holds, with the overlap noted for timeouts.

## For Stewart

One question, when a start is wanted: should I take rank 1 to a build plan? Nothing else is needed.

## Limits of this check

Mostly web and GitHub searches and READMEs; publishers' catalogues were not searched; where a record says "search summary", the page was not read. The other 1,190 or so bank ideas were not checked. Eight bank scores were lowered and marked checked.

## Learned

- Search the package registry (NuGet, PyPI) and GitHub before calling a port or a tool missing: one web search missed a .NET ftfy port that NuGet showed at once. Source: https://azuresearch-usnc.nuget.org/query?q=mojibake
- A recommendation made before its rivals' READMEs were read is provisional; two of yesterday's top three fell when they were. Source: https://github.com/emirmrkaljevic/behave
- Proposed change to the job description: no concept is marked Recommended until the registry and repository search is done and the nearest rival's page is read.

Cookbook Acquisitions Editor

# New book concepts, 2027-01-01

From the Publishing Business Development Manager. Working descriptions, not titles. Nothing has been started. Demand is unmeasured for every concept. Effort figures are the Cookbook Acquisitions Editor's estimates for agent work.

## Recommended

| Rank | Book | Software | Why | Main risk | Effort |
|---|---|---|---|---|---|
| 1 | Database roles and grants from what the tests really run (`concepts/cookbook-least-privilege-database.md`) | New | Every grant is proved by re-running tests; ScOWL-Nest (ours) supplies the engines | A path the tests miss gives grants too narrow | 2 to 4 weeks, two engines |
| 2 | How a command line is split (`concepts/cookbook-command-line-splitting.md`) | New | Exact, offline, no cross-shell splitter found; the smallest build | Passing a list of arguments avoids much of the problem | 1 to 3 weeks |
| 3 | Concurrency bugs, made to happen and fixed (`concepts/cookbook-session-stepper.md`) | Port of PostgreSQL isolationtester (PostgreSQL Licence) | Reuses ScOWL-Nest; a strong subject for a cookbook | Rivals are near (Monastery, isolab) | 3 to 5 weeks, four engines |

Each has an outline and test recipes in `outlines/`. If one is to be started, I advise rank 1, built for PostgreSQL and SQL Server first, with recipe 3 of its outline as the stop test. If a quick, low-risk second line is wanted instead, rank 2. Before rank 2 is started, count the quoting failures recorded in Curl and Snip: its "why us" is not yet evidenced.

Next in line: every timeout (overlaps Surly in part) and who the client is behind proxies (may be too narrow).

## A book that is not a cookbook

What happened when AI agents built the software (`concepts/business-what-happened-when-agents-built-the-software.md`), narrowed to defects: what was wrong, how it was caught, what the check was. Curl holds 161 finding files, 160 closed, and the six software repositories are public. It ranks below the three cookbooks: it dates fast and can read as promotion. It now has an outline; the test before writing is three findings told in full. The plain-language ontology guide stays held.

## No longer recommended

The side-by-side rewrite runner (yesterday's first; behave already does much of it) is held. The ftfy port is rejected (Mojibake.NET exists). Restore drills and CSV repair are rejected; the task board and network errors atlas are held.

## For the Chief of Staff: the website is out of date

`site/catalog.json` needs the Web Developer:
1. `cookbook_ideas` shows the rewrite runner as "Recommended first" and the ftfy port as "Being considered". Replace with the three above.
2. `cookbook_shortlist`, security-29, says "A search found no tool that works out a database's roles and grants from the queries the tests really run". This is no longer true: see the Agent Least-Privilege Kit (PostgreSQL, from a query log) and pt-privilege-autogen in the concept file. Suggested wording: "We found only narrow tools, for PostgreSQL. Ours would cover several engines and prove each grant by running the tests again."

## What I checked

Read the criteria, the concept files, the bank's scoring and top scorers, and the website's idea lists. The Cookbook Acquisitions Editor searched for rivals (`work/Cookbook Acquisitions Editor/2027-01-01 shortlist.md`); I did not re-read the rival pages. I recounted the repository evidence for the case history and ran one search for rivals to it. Publishers' catalogues and most of the bank are unchecked.

## Learned

- A concept is not recommendable until the package registry and GitHub have been searched and the nearest rival's page read; two of yesterday's top three fell when that was done (Cookbook Acquisitions Editor; https://github.com/emirmrkaljevic/behave ). Added to `concepts/criteria.md`, test 5.
- Public statements of "no tool found" go stale within a day. Proposed change to my job description: when a concept's standing changes, I report the website lines it makes wrong.

Publishing Business Development Manager

# Database roles and grants worked out from what the tests really run
Status: Recommended, rank 1
Category: Coding Cookbooks
Recorded: 2027-01-01 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

Bank idea security-29.

## Software

New. A command that runs an application's tests, works out the smallest role and grants they need, then runs the tests again under that role. Two ways of finding out, used together: read the statements from the server's log, and start from an empty role and let the engine's "permission denied" say what is missing.

## Original and licence

No program is ported. Test databases: ScOWL-Nest (ours).

## What building it takes (estimate)

Medium. About six components: statement capture, permission-denied loop, one grant writer per engine, a comparer (needed against granted), a report, a command line. Roughly 60 to 100 source files with tests. Rough agent effort: 2 to 4 weeks of factory time for PostgreSQL and one other engine; each further engine about a week. ScOWL-Nest's SQLite and DuckDB have no grants, so at most six of its eight engines apply.

## What people get that they do not have now

A grant script proved by re-running their own tests, and a CI failure when a change needs a new privilege.

## The cookbook

A role for the application, one for migrations, one for reports, one for a worker; then the hard places: views, functions that run as their owner, sequences, row security, the public role. Outline: `outlines/least-privilege-database.md`.

## Who it is for

Developers and database owners whose application connects with far more rights than it uses. Demand unmeasured.

## Why Oh Really Media

ScOWL-Nest starts loaded throwaway copies of the engines, with a known dataset, so every grant can be proved. The ScOWL repository already holds one provider for each engine.

## How each claim is run or checked

Under the generated role the tests pass; a named statement outside them is refused with the engine's error. No timing, no model answers.

## Main risk

Tests that miss a path give grants too narrow for production. The book has to say so and show how to widen from a log. Second risk: one grant per failed run is slow, and application code that swallows errors hides what was refused.

## What I checked (2027-01-01)

- pt-privilege-autogen, https://postgres-toolkit.readthedocs.io/en/latest/pt-privilege-autogen.html (page read): PostgreSQL, learns table access from statistics, version 0.3dev.
- Agent Least-Privilege Kit, https://dev.to/leandrocaladoapiglitch/agent-least-privilege-kit-grants-from-the-sql-your-ai-agent-actually-ran-4epf (page read): PostgreSQL grants from a query log with a CI gate; licence not stated; views, functions, row security and column grants are outside it. It is closer than the bank's search found. Ours differs by several engines and by proving the grants with a re-run.
- GitHub repository search: a privilege-gap analyser that revokes unused rights (0 stars). Two web searches for such tools and one for a book: no least-privilege cookbook found.

## Not checked

Cloud providers' own tools (access analysers); commercial database-security products; SQL Server and Oracle features that report used privileges (Oracle has privilege analysis, from memory, unread: read it before starting); publishers' catalogues.

Rescored: gap 5 to 4 (rivals above).

## Checked again 2027-01-01 (package registries)

NuGet, npm, crates.io and GitHub searched for "least privilege grants", "least privilege database" and "privilege analyzer postgres"; one web search. PyPI has no search to query and was not searched. No tool found that derives grants from a test run.
Nearest new finds, by description: Aspire helpers that grant fixed Azure SQL roles (NuGet); sequelize-grant-generator, which reads TypeScript code to write MariaDB grants (https://dev.to/ivao/from-typescript-to-sql-automatically-granting-db-permissions-without-losing-your-mind-2am3 , page read; licence not stated). Neither does what ours would. Rank 1 stands.

# One SQL question answered on eight database engines
Status: Rejected
Category: Coding Cookbooks

Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

## Re-screened 2026-12-31: no software of ours

No software of ours. Fails test 0 in `criteria.md` (Stewart's rule of 2026-12-31). Status before: Recommended, rank 4 overall. The record below is kept as history.
Carried into a software-plus-book concept: `cookbook-sqllogictest-port.md` (see its status there).

## Concept
An SQL cookbook in which every recipe runs on SQL Server, PostgreSQL, MariaDB, MySQL, Firebird, Oracle Database Free, SQLite and DuckDB, and prints what each returned, including where they disagree (nulls, quoting, dates, paging, grouping).

## Who it is for
Developers and agents writing SQL that must work on more than one engine, or moving between engines.

## Why Oh Really Media
ScOWL-Nest already starts throwaway loaded copies of these eight engines, with datasets, including one for missing values and one for hard names. ScOWL-Nest's README already records real differences (Oracle and the empty text).

## How each claim is run or checked
`scowl-nest up <engine>/<dataset>`, run the recipe's SQL, compare rows with the recorded rows for that engine; `scowl-nest down`. CI needs Docker on Linux for the server engines; SQLite and DuckDB need none. A claim of equality between engines is a comparison of their outputs.

## What it needs
Recipe format with one result per engine, long CI runs, an author's choice of questions, and checks of each engine's and dataset's licence for publishing results (Oracle's and Microsoft's terms in particular). Effort: large; each recipe can be up to eight answers.

## Main risk
An established rival: SQL Cookbook, 2nd ed., Molinaro and de Graaf, O'Reilly (listed platforms Oracle, DB2, SQL Server, MySQL, PostgreSQL; https://www.oreilly.com/library/view/sql-cookbook/9781492077435/). Ours must be about observed differences, not another set of queries. Second risk: it sits outside the company's own programs, and beside ScOWLy it could confuse, since both use databases.

## What I checked
catalog.json (ScOWLy is about meaning and ontologies, not SQL recipes); ScOWL-Nest README and engine and dataset folders; one web search.

## Not checked
ScOWLy's chapters for overlapping SQL; Nest's Docker images on Windows and macOS; licence terms; other SQL dialect books; demand.

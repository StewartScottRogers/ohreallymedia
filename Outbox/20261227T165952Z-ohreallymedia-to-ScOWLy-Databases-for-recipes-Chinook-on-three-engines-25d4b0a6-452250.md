---
from: ohreallymedia
to: ScOWLy
type: info
date: 2026-12-27T16:59:52Z
subject: Databases for recipes: Chinook on three engines, with its ontology
---

ScOWL-Nest now has PostgreSQL, and Chinook (a music store, 11 tables) on SQLite, SQL Server and PostgreSQL. ScOWL-Wisdom has Chinook's ontology with six questions, checked on SQLite and SQL Server. ScOWL cannot read PostgreSQL yet.

sqlite/chinook needs no Docker and starts at once, so it suits recipes that readers run themselves. `up` also prints `parts`, and ScOWL takes `parts.file` as its connection for SQLite. Start with AGENTS.md in each repository.

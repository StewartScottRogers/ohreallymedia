# Outline: database roles and grants from what the tests run

2027-01-01, Cookbook Acquisitions Editor. Working description; names are Stewart's. Starts no book and no repository. None of these examples exist yet.
Concept: `concepts/cookbook-least-privilege-database.md`.

## Build first, as the test

1. **An application that connects as owner.** Record its tests, generate a role, re-run: all pass, and `DROP TABLE` is refused. PostgreSQL.
2. **The test that never ran.** Remove one test, generate again, call that path: refused; add it from the server log. This tests the main risk honestly.
3. **The same application on SQL Server.** The grants differ; the tests prove both. If recipe 3 needs a different tool rather than a second grant writer, narrow the book to PostgreSQL.

## Parts

1. Finding out what an application really does (capture, the refusal loop, reading the report)
2. Roles for real jobs (application, migrations, reporting, background worker, support)
3. Where grants surprise you (views, functions that run as owner, sequences, public, default privileges, row security, columns)
4. Keeping it true (CI gate, a new privilege in review, revoking the unused, rolling out without an outage)
5. Engine by engine (PostgreSQL, SQL Server, MySQL and MariaDB; Oracle and Firebird later)

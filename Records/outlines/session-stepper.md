# Outline: database concurrency bugs, made to happen and fixed

2027-01-01, Cookbook Acquisitions Editor. Working description; names are Stewart's. Starts no book and no repository. None of these examples exist yet.
Concept: `concepts/cookbook-session-stepper.md`.

## Build first, as the test

1. **Lost update** on PostgreSQL and MySQL at their default levels: same spec, forced order, the final row differs or not; then the fix.
2. **Two workers taking one job** on PostgreSQL, SQL Server and MariaDB: which step blocks, and the skip-locked form.
3. **A deadlock** on SQL Server: the stepper reports the blocked step and the victim without any fixed wait. This is the hardest claim and the difference from Monastery; if blocking cannot be read from the engine, stop.

## Parts

1. Forcing an order (the spec file, blocking, reading the result)
2. Lost and overwritten data
3. Rules across rows (double booking, write skew)
4. Locks, waits and deadlocks
5. Queues, counters and retries
6. The same spec on another engine
7. Schema changes while others work (later)

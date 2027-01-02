# Backups proved by restoring them
Status: Rejected
Category: Coding Cookbooks
Recorded: 2027-01-01 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

Merges bank ideas security-51, devops-62, frontier-115 and commandline-23.

## Software

New restore-drill runner.

## Why rejected

Several open tools already do it, so a new one would give a user little: restore-drill, https://github.com/RamazanKara/restore-drill (README read; Apache 2.0; PostgreSQL, MySQL/MariaDB, Redis, etcd); Databasus (Apache 2.0), backup-verify, backup-restore-verifier and restore-checker (search summaries only). The bank's gap score of 4 was wrong; rescored to 2.

## Would revive it

A job none of them does, for example proving application invariants after point-in-time recovery, found by reading them.

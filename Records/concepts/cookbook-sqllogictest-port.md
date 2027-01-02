# A .NET runner for sqllogictest files, and one SQL question on eight engines
Status: Held
Category: Coding Cookbooks
Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

## Software

Port. A runner for sqllogictest files on .NET, recording each engine's own answer.

## Original and licence

https://sqlite.org/sqllogictest . Its copyright file offers GPL, BSD, MIT or CC0 (search summary only; the site blocked the fetch, so read it before porting; an older source header says GPL 2). A Rust runner exists: https://github.com/risinglightdb/sqllogictest-rs (Apache 2.0 by GitHub's licence field).

## What building it takes

Medium: a parser and drivers for eight engines.

## What people get that they do not have now

Runs from .NET against ScOWL-Nest engines and keeps a result per engine. The Rust runner may already give most of this.

## The cookbook

SQL tasks with each engine's recorded answer.

## Main risk

An existing maintained runner, and SQL Cookbook (O'Reilly) as the rival book. Held: the gain over the Rust runner is unproven.

## What I checked

Search result for the copyright file; licence field of sqllogictest-rs.

## Not checked

The copyright file itself; .NET runners; engine terms for publishing results.

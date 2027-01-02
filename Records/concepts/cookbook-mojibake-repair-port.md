# A C# port of ftfy, and repairing and preventing garbled text
Status: Rejected
Category: Coding Cookbooks
Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

## Rejected 2027-01-01 (was rank 3): the port exists

Mojibake.NET, https://github.com/IsraelIyonsi/Mojibake.NET , NuGet package Mojibake 0.2.0 (MIT; package file and README read; repository created 2026-08-06), ports ftfy 6.3.1's encoding repair to .NET, with explanations, and reports parity tests against ftfy. Yesterday's single web search missed it; the NuGet search found it at once. What is left (ftfy's other fixers and its command) is too little for a new tool. Would revive it: that package abandoned with a fault users need fixed. ftfy's LICENSE.txt was read again: Apache 2.0.

## Software

Port. ftfy, the Python library and command that repairs mis-decoded text, as a .NET library and command.

## Original and licence

https://github.com/rspeer/python-ftfy . Apache License 2.0 (LICENSE.txt read). A port is allowed: keep the licence and credit, and mark the changes.

## What building it takes

Medium: the repair rules and their test cases port directly; .NET's handling of legacy code pages and surrogate pairs needs care.

## What people get that they do not have now

The same repairs inside a .NET program or as one native-runtime command, with no Python. No .NET port turned up in one web search; Go, TypeScript and Elixir ports did.

## The cookbook

Damage text on purpose (wrong code page, double encoding, BOM, normalisation, case rules, database collation), then repair it with the tool and prevent it in code.

## Who it is for

Developers moving text between files, programs, systems and databases.

## Why Oh Really Media

Weaker than ranks 1 and 2: it uses our porting method (differential tests against a pinned original), not a body of encoding lessons.

## How each claim is run or checked

Exact bytes before and after; the port compared with ftfy on the same inputs.

## Main risk

The book may be more about encoding than about the tool, and the audience for a .NET port is unknown.

## What I checked

LICENSE.txt; one web search for .NET ports.

## Not checked

NuGet searched directly; a NOTICE file; size of the source; demand.

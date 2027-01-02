# How a command line is split: bash, cmd, PowerShell and Windows programs
Status: Recommended, rank 2
Category: Coding Cookbooks
Recorded: 2027-01-01 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

Bank idea formats-63.

## Software

New. A library and command that, given a command line and a shell, says which arguments the program will receive; given a list of arguments, builds the line for that shell; and an observe mode that runs the real shell with an argument-printing program to check itself.

## Original and licence

No program is ported.

## What building it takes (estimate)

Small to medium. A splitter and a quoter for each of about six targets (POSIX sh and bash, cmd.exe, Windows PowerShell, PowerShell 7, the C runtime, CommandLineToArgvW), one argument printer, one observe harness, a command line. Roughly 40 to 70 source files. Rough agent effort: 1 to 3 weeks; cmd.exe and PowerShell are the slow parts. Only the documented and observed subset of each shell's grammar, not expansions in general.

## What people get that they do not have now

An answer to "what will the program actually get" without trying it on every system, and a check for CI.

## The cookbook

Spaces, quotes, trailing backslashes, percent signs, empty arguments, non-ASCII text, batch files, one shell starting another, ssh and container entry points. Outline: `outlines/command-line-splitting.md`.

## Who it is for

Anyone who builds a command line in a script, a build file, a program or an agent's tool call. Demand unmeasured.

## Why Oh Really Media

Curl and Snip are command lines run on three systems. Which of their recorded failures were quoting failures has not been counted; do that before starting.

## How each claim is run or checked

Exact argument lists, observed from the real shells on Windows and Linux runners. Deterministic and offline.

## Main risk

Readers can pass a list of arguments to a process and avoid much of the problem. The book must spend its pages where no list is possible: shells, CI files, batch files, ssh. Shell behaviour also differs by version (PowerShell 7 changed how it passes arguments to programs).

## What I checked (2027-01-01)

- Shescape, https://github.com/ericcornelissen/shescape (README read; MPL-2.0): escapes input for Unix shells, cmd and PowerShell, in JavaScript. It escapes; its README does not offer to say how a given line splits.
- https://daviddeley.com/autohotkey/parameters/parameters.htm , https://nullprogram.com/blog/2022/02/18/ , https://slai.github.io/posts/powershell-and-external-commands-done-right/ (search summaries only): good free explanations of parts of the subject.
- GitHub repository searches and two web searches for a cross-shell splitter or visualiser: none found.

## Not checked

Books on shells; libraries in other languages (shlex, mslex) beyond their names; demand.

Rescored: demand 5 to 3 (no evidence for "very many, weekly").

## Checked again 2027-01-01 (package registries): narrower than first recorded

- winquote, https://github.com/pollenjp/winquote (crates.io README read; 0.1.1): builds command lines for the C runtime, cmd.exe and PowerShell, and refuses what it cannot guarantee. The building half exists for Rust on Windows.
- @ac-kit/shell-syntax (npm, description only; BSD-3-Clause): quoting per shell dialect. neotales-args (crates.io README read): splits and joins, not by real shell rules.
- A gist, https://gist.github.com/Mike111177/52e8207a612ef3b3ad278bc5d23ccf2a (page read; no licence stated): prints how cmd, PowerShell and bash split one line, by running them.

What is still ours: saying before running what a given line becomes, for each shell including POSIX, and checking that in CI. Rank stays 2; the library must lead with predict and observe, not quoting.

## Our own evidence, counted 2027-01-01

Six kinds of failure are recorded in our repositories (text search of Markdown files; not a full count of incidents):

1. Windows PowerShell 5.1 strips double quotes inside an argument (Curl tasks, Snippy recipes and reviews, Snip BL-575).
2. Windows PowerShell 5.1 drops an empty argument (Snippy).
3. `powershell -File` joins or re-quotes a list of arguments (Curl, Surl tasks).
4. Git Bash rewrites arguments that look like paths (Surly, many files; Curl; Snip).
5. cmd.exe also splits on comma, semicolon and equals (Curl, Surly).
6. An unquoted path with spaces is split (Surl).

Kind 4 is not among the planned targets. Add Git Bash (MSYS) to them.

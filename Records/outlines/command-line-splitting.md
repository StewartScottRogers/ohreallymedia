# Outline: how a command line is split

2027-01-01, Cookbook Acquisitions Editor. Working description; names are Stewart's. Starts no book and no repository. None of these examples exist yet.
Concept: `concepts/cookbook-command-line-splitting.md`.

## Build first, as the test

1. **A path with spaces and a trailing backslash** given to a Windows program from PowerShell 5.1, PowerShell 7 and cmd: the predicted and observed arguments agree and differ between shells.
2. **A value containing `&` and `%` passed to a batch file**: show the injection, then the safe form.
3. **One command through two parsers** (a CI step that starts a shell that starts a program): predict, observe, fix.

If the predictor cannot match the real shell on these three, stop.

## Parts

1. Who splits the line (Unix gets a list; Windows programs split it themselves)
2. POSIX shells
3. cmd.exe and batch files
4. PowerShell, old and new
   Also Git Bash (MSYS), which rewrites arguments that look like paths: recorded in Surly, Curl and Snip.
5. Crossing boundaries (CI files, ssh, containers, scheduled tasks, agent tool calls)
6. Building command lines safely from code

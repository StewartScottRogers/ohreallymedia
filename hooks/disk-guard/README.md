# Disk guard

A Claude Code `PreToolUse` hook that refuses to start a big build or image pull when the system drive has under 20 GB free. The commands and the limits are in [`rules.json`](rules.json). It needs Node.js 18.15 or later.

## Put it in a project

From AgentJig.Claude:

```
node compat/install.js disk-guard <project folder>
```

It copies `compat/` and `hooks/disk-guard/` into the project and adds one `PreToolUse` hook to its `.claude/settings.json`. Nothing else in the settings changes, and running it again only brings the copied files up to date. The project needs Node.js 18.15 or later on the path; without it the guard does nothing and blocks nothing. Commit what it copied and changed.

## Turn it off

| To turn off | Do |
|---|---|
| This tool | Create the file `.agentjig/off-disk-guard` in your home folder |
| Every AgentJig tool | Create the file `%LOCALAPPDATA%\darkfactory\tools-off`, or set `AGENTJIG_OFF=1` before starting Claude Code |

Delete the file to turn it on again. It works from the next command.

## Remove it

```
node compat/install.js disk-guard <project folder> --remove
```

Run from AgentJig.Claude, it also deletes the files it copied.

## When it breaks

It never takes Claude Code down. If it cannot do its job it says so and lets the command run. After three failures in a row it stays off until it or Claude Code changes, or you delete `.agentjig/disk-guard.failures` in your home folder.

## What it does not do

- It does not stop a build that is already running. Under 15 GB it says to stop one.
- It reads the command line, not what the command does. A build inside a script, or inside `cmd /c "..."` or `pwsh -c "..."`, is not seen. A line of a here-document that starts like a build command is taken for one.
- It protects against an accident, not against somebody who means to get round it.

## Test it

```
node --test hooks/disk-guard/test.js
```

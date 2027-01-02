# Disk guard

A Claude Code `PreToolUse` hook that refuses to start a big build or image pull when the system drive has under 20 GB free. The commands and the limits are in [`rules.json`](rules.json). It needs Node.js 18.15 or later.

## Put it in a project

From AgentJig.Claude:

```
node compat/install.js disk-guard <project folder>
```

It copies `compat/` and `hooks/disk-guard/` into the project and adds one `PreToolUse` hook to its `.claude/settings.json`. Nothing else in the settings changes, and running it again only brings the copied files up to date. It writes over and deletes only files holding a text that AgentJig.Claude has committed: a file of the project under one of those names stops the installation, and a changed one stays when you remove the tool. The project needs Node.js 18.15 or later on the path; without it the guard does nothing and blocks nothing. Commit what it copied and changed.

## The disk watcher

The guard refuses to start a build; the watcher ends one that is filling the disk. When the guard lets a listed command through, it starts one watcher for the session, which runs on its own. Under 15 GB free it ends that session's own listed builds, and says so with the next command. The command itself runs unchanged. It needs Windows. [The design](../../Design/disk-watcher.md).

It ends a process only when its parents lead to the session's own Claude Code process, it started after the watcher, and it or a parent is a listed command. Shown in real sessions for the Bash and PowerShell tools, in the foreground and the background, and for the Monitor tool.

**It ends more than builds.** It ends every listed command of the session, so a long-running `docker run`, `docker compose up` or `dotnet run`, such as a server that the session started, is ended too.

**Failures.** After three failures in a row it stays off, until it or Claude Code changes or you delete `.agentjig/disk-watch.failures` in your home folder. A good reading clears the count.

**Not covered:**

- **A container started by `docker run` goes on running** when the watcher ends the command, and so, it is expected, does one started by `docker compose`. Stop it yourself.
- A build started by a shell inside another shell, such as from a script, or left running after its shell has gone. The watcher says that it saw it and leaves it. A build inside a script that no listed command was run before starts no watcher at all.
- `dotnet` build servers, which can go on working after the `dotnet` command is ended.
- Gradle and Maven, which run as Java.
- A Docker pull that another client is also waiting for: the daemon goes on for that one.
- A disk that loses more than 5 GB between two readings, 15 seconds apart.

Ending the Docker client was seen to stop the daemon's work, for a build and for a pull (Docker 29.10.2).

## Turn it off

| To turn off | Do |
|---|---|
| The guard and the watcher | Create the file `.agentjig/off-disk-guard` in your home folder |
| The watcher only | Create the file `.agentjig/off-disk-watch` in your home folder; a running one ends within 15 seconds |
| Every AgentJig tool | Create the file `%LOCALAPPDATA%\darkfactory\tools-off`, or set `AGENTJIG_OFF=1` before starting Claude Code |

Delete the file to turn it on again. It works from the next command.

## Remove it

```
node compat/install.js disk-guard <project folder> --remove
```

Run from AgentJig.Claude, it also deletes the files it copied and nobody changed since.

## When it breaks

It never takes Claude Code down. If it cannot do its job it says so and lets the command run. After three failures in a row it stays off until it or Claude Code changes, or you delete `.agentjig/disk-guard.failures` in your home folder.

## What it does not do

- The guard itself does not stop a running build: the watcher does, with the limits above.
- It reads the command line, not what the command does. It looks past `if`, `then`, `do`, `!` and the like, and past `timeout`, `sudo`, `env`, `nice`, `xargs` and a few other such programs. A build inside a script, or inside `cmd /c "..."` or `pwsh -c "..."`, is not seen. A line of a here-document that starts like a build command is taken for one.
- It protects against an accident, not against somebody who means to get round it.

## Test it

```
node --test hooks/disk-guard/test.js hooks/disk-guard/watch.test.js
```

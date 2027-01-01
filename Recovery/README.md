# Recover the dark factory

For when the computer is gone. Start here on any Windows 10 or 11 computer.

**Have ready:** your GitHub and Claude passwords and two-factor recovery codes, an administrator account, and
an internet connection.

## 1. Shut out the old computer
If it was lost or stolen, sign out its sessions first: GitHub (Settings, Sessions, and Applications) and your
Claude account settings.

## 2. Download one file and run it
Download [Recover.cmd](https://raw.githubusercontent.com/StewartScottRogers/ohreallymedia/main/Recovery/Recover.cmd)
(right-click, *Save link as*), then double-click it. If Windows warns about a downloaded file, choose
*More info*, *Run anyway*.

Or paste this into PowerShell:

```
irm https://raw.githubusercontent.com/StewartScottRogers/ohreallymedia/main/Recovery/Recover.cmd -OutFile $HOME\Recover.cmd; & $HOME\Recover.cmd
```

## 3. Answer what it asks
It signs you in to GitHub, asks for your git name and email, and installs what is missing. Say yes to the
administrator prompts. Docker may want a restart: restart, then run `Recover.cmd` again. Running it again is
always safe.

## Where it goes
An existing `Repos` or `Repo` folder at the top of a permanent drive is used. Otherwise `Repos` is made, on the
only suitable drive or on the one you pick from a numbered list (`C:` is the default). **GitHub wins:** checkouts
already there are overwritten to match it, after their old changes are saved in `Repos\_saved`.

## 4. Tell Claude
When Claude starts, sign in and type `Recover the dark factory`.

## Stopping the factory
In `C:\repos\ohreallymedia\Recovery`:

- `Close-Factory.cmd`: every session saves and pushes, everything is backed up, then they stop. If anything is not
  saved, they are left running and you are told why.
- `Panic-Stop.cmd`: for an emergency. Locks the screen at once, backs up, stops every session, then signs out of
  GitHub and Claude once the backup has succeeded. It asks nothing. Nothing is erased. On a virtual machine, lock
  the physical computer too.

## If it stops
Read the last message, fix that one thing and run `Recover.cmd` again.

## Not recovered
Conversations in progress, changes made after the last backup (at most about 30 minutes while the old computer
was signed in), and keys that existed only on the old computer.

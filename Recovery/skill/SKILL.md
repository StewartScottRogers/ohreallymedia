---
name: recover-dark-factory
description: Use when Stewart says "recover the dark factory": the old computer is lost or broken and this one must take over. Also use to resume a recovery that was interrupted.
---

# Recover the dark factory

The old computer is gone. This one is new, or old and out of date. Nothing is copied from the old one: everything
comes from GitHub, which wins over anything already here. The repositories are in the `Repos` (or `Repo`) folder at the
top of a permanent drive; call it `<Repos>`. The scripts are in `<Repos>\ohreallymedia\Recovery\`, and every step is
safe to run again.

Keep a record in `%LOCALAPPDATA%\darkfactory\recovery.md`: each stage as it finishes, with what it found. If the
file is there, a recovery was interrupted: carry on from the first stage not in it.

Never delete or force-push. Only `Recover-Repos.ps1` overwrites a checkout, and it saves the old changes to
`<Repos>\_saved` first.

1. **Confirm, once.** Ask Stewart: is the old computer gone or switched off? Two factories on the same repositories
   would work against each other. If it was stolen, remind Stewart to sign its sessions out of GitHub and Claude.
2. **Computer.** `powershell -File Recovery\Check-Computer.ps1 -Install`. List what still needs a person.
3. **Leftovers.** On an out-of-date computer, if `herdr agent list` shows sessions from before, tell Stewart and
   close them before going on.
4. **Repositories.** `pwsh -File Recovery\Recover-Repos.ps1`.
5. **Unpublished work.** `pwsh -File Recovery\Restore-Work.ps1`. If it lists more than one other computer, check
   with Stewart that the newest is the one that was lost (`-OldComputer <id>` chooses another).
6. **Backup.** `pwsh -File Recovery\Register-Backup.ps1`, run the task once, then `Recovery\Check-Backup.ps1`.
7. **Where things stopped.** `pwsh -File Recovery\Survey-Repos.ps1`. A message claimed by the lost computer runs
   out after a day; leave it until then.
8. **Start the factory** with the `dark-factory` skill.
9. **Hand out the work.** Type into each repository's session, signed `— Chief of Staff, Oh Really Media`: that the
   computer was recovered; its folder under `<repository>.recovered`, if any, to compare with its branch and keep
   what is wanted; its tasks in Doing, open pull requests and failed runs; check messages and start the watcher.
10. **Report** in a few lines: recovered, lost (anything after the newest change in stage 5), and what only Stewart
    can do (sign-ins, signing keys, nuget.org).

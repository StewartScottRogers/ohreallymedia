---
name: dark-factory
description: Use when Stewart says "start the dark factory" (or asks to start, restart or check it), typically after a reboot. Launches each repository's hrdrClaudeNative.cmd in turn and answers its startup questions with yes.
---

# Start the dark factory

Stewart asked for this on 2026-12-31: run the scripts one after another, and answer yes to the startup
questions, including those about access to other folders.

Order, one at a time, each finished before the next: ohreallymedia, ScOWLy, ScOWL, Surly, Surl, Curl, Snippy, Snip (the last five added by Stewart, 2026-12-31), AgentJig.Claude (added
2027-01-01), AgentJig.Herdr (Stewart, 2027-01-01: "make sure they are part of the dark factorry
recover and start and close tooling"). All ten, every time. ScOWL-Nest and ScOWL-Wisdom are folders of ScOWL (Stewart, 2027-01-01). Each AgentJiggy handbook merged into its AgentJig repository (Stewart, 2027-01-01). The Engineering Manager is a sub-agent in ohreallymedia; the AgentJig repository was deleted (Stewart, 2027-01-01).
Not the copies in `ScOWL.scratch` or any other `.scratch` folder.

For each:

1. `pwsh -NoProfile -File C:\Users\srclaude\.claude\skills\dark-factory\start-one.ps1 -Repo <name>`
   (timeout 600000). `ALREADY RUNNING` means go to the next one.
2. Read the screen: `herdr pane read <pane>`. Give Claude a few seconds to appear.
3. Answer startup questions with yes: folder trust, access to additional folders, the
   bypass-permissions warning ("Yes, I accept" is usually not the default), MCP servers in the project.
   Use `herdr pane send-keys <pane> Down` / `Enter`, and read the screen again after each answer.
   Read the screen as soon as the tab exists and check `❯` is on Yes before `Enter`. Seen 2026-12-31 on
   Surly: the trust question cancelled itself or the tab vanished (cause unknown). Running step 1 again worked.
4. It has started when the screen shows the Claude input prompt.

Yes covers startup questions only. Anything else (a sign-in, a licence, spending money, deleting something,
or a question from a session already at work) goes to Stewart. If a script shows an error, report it and
carry on with the rest.

Finish with one line for each repository: started, already running or failed.

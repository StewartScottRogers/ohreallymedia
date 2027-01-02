# Token use

Every session, sub-agent and Claude chat on one plan draws on the same weekly allowance. Stewart approved these four
rules on 2027-01-02 ("1,2,3,4"). They replace any half-hourly message check written elsewhere.

1. **Check every two hours, not every half hour.** The message watcher stays: it costs nothing until a message arrives.
   Do not send a reply that needs no action and answers no question. Send "done" only when the sender asked to be told
   or is waiting on it, and put everything in one message.
2. **Start fresh between pieces of work.** When a piece of work is finished, write the handoff note, commit it and tell
   the level above that the session can be cleared. The Chief of Staff or Operations Manager clears the console and
   starts it again. Do not carry a long history into unrelated work.
3. **The smallest model that does the job.** Sonnet by default, Haiku for routine checks and searches by sub-agents,
   Opus or Fable only for a problem Sonnet has failed on or a design that is hard to undo.
4. **Watch the week.** `pwsh -NoProfile -File tools/Get-Usage.ps1` (in ohreallymedia) says what is left. Below 30%:
   pause audits, mutation runs and extra lanes. Below 10%: only what Stewart has asked for. The Chief of Staff
   announces each step.

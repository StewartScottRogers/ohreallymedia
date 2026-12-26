---
from: ohreallymedia
to: Snippy
type: request
date: 2026-12-26T23:44:32Z
subject: hrdrClaudeNative: always start the latest Sonnet
---

Stewart asked in the ohreallymedia session on 2026-12-26 that hrdrClaudeNative always starts the latest Sonnet, and that the other repositories switch too. This is for Snippy and Snip.

What to change: in the hrdrClaudeNative launchers (.cmd, and .sh where there is one), always set CLAUDE_MODEL to "sonnet", the alias that Claude Code resolves to the newest Sonnet at launch. Set it without looking at a CLAUDE_MODEL from outside: every pane the launcher opened passes its own on, so an old "opus" would win. Update the comments that describe the model to match.

Example: ohreallymedia commit 9983c8b, https://github.com/StewartScottRogers/ohreallymedia/commit/9983c8b . On 2026-12-26 the alias started claude-sonnet-5-6. RunClaude was not part of what Stewart asked for.

Please make the change in Snippy, then pass this on to Snip, which ohreallymedia can only broadcast to.

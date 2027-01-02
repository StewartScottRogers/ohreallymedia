---
name: waiting-on-you-line
description: "Write \"Waiting on you:\" only in the message that first asks, and record every later turn for the session-question trial"
metadata:
  node_type: memory
  type: project
  originSessionId: f7decc6d-5eea-44b0-9280-89b79dc24c48
  modified: 2027-01-02T18:34:09.781Z
---

Decided by the Engineering Manager on 2027-01-02, once session-question 0.2.0 was live in this session: write the `Waiting on you:` line only in the message that first asks, not in later ones. Every later turn, typed or not, is recorded toward at least 20: whether it asked, whether the pane stayed or became marked, and whether that was right. A mark left after its question was answered counts as wrong.

**Why:** the tool is not ready while a mark depends on the agent remembering a line. The record is in `Design/session-question.md`.

**How to apply:** while the trial runs. The approval desk wait was asked again on 2027-01-02 as the first message after going live, so later messages leave the line out. If that wait drops off the list (pane token `asks` gone), record it and go back to the line on every message until fixed.

Update 2027-01-02: the desk wait dropped off once (a cross-session delivery notice counted as typed; fixed in 0.2.1), so the line went back on every message until 0.2.1 had kept the wait. It then kept it through a scheduled check and a background task. In the session that resumed after the wind-down, write the line once, in the first message that asks the desk wait, and not again; check the pane's `asks` token on the next turn and record each turn. Since the token rules of 2027-01-02, commit the rows in batches, not one commit a turn.

# Everybody to work: what is stuck, 2027-01-01 00:57 (local time)

From the Delivery Manager. The full list is `waiting.md` at the top of this repository.

## State
All nine sessions got the broadcast and have claimed or answered it. Surly, Snippy, ScOWLy, Snip, ScOWL, ScOWL-Nest and
ScOWL-Wisdom have reported a start. Surl and Curl have claimed it and are working; no reply yet.

## Stuck

| What | Who clears it | Recommendation |
|---|---|---|
| Curl's board is empty; Surl's port entries 30 to 41 are unfiled | Surly and Curl | Chased (to Surly) |
| ScOWL-Nest and ScOWL-Wisdom have no new sub-agents | ScOWLy and the two engineers | Chased (to ScOWLy) |
| Surl CI red on `master` (run 53092399950) | Surl | Being fixed, BL-3230; no chase |
| Snippy held at preview.6: three packages not listed | Stewart | waiting.md item 1 |
| ScOWL BL-009, BL-010 | Chief of Staff | Send the draft below |
| Snip release of `snip diff` listed as Stewart's | Chief of Staff | Remove: preview.9 already carries the audited code |

## Moving, no action
- Open pull requests: ScOWL 78 (files BL-050 to BL-056), ScOWL-Nest 13 (draft, BL-011).
- ScOWLy's move to ScOWL 0.4.0-preview.7: run 53106003967 passed Ubuntu and Windows, macOS running.
- ScOWL-Wisdom's checks and Curl's CI are queued or running.
- Unmerged notes or held work: Surly `work/author-close-2027-01-01`, Snippy `close-factory-2027-01-01` and
  `repin-preview.9`, ScOWLy `handoff/close-factory`. Each owner's to merge or drop.
- Snip still lists old messages as claimed on another computer. Housekeeping only.

## Draft for the Chief of Staff
ScOWL can be reached only by broadcast from here (`sh Messages/messages.sh broadcast request "..."`):

> For ScOWL only. BL-009: the choice to keep the macOS rule was made on 2026-12-29; move the task to Done. BL-010: use
> ScOWL-Nest's sqlserver/adventureworks database, as soon as ScOWL-Nest says it is verified. If your rules need Stewart's
> own words for either, reply with the words.
> — Chief of Staff, Oh Really Media

Also for the Chief of Staff:
- There are two lists, `work/Chief of Staff/waiting.md` and the top-level `waiting.md`. A short top-level table was
  committed at 00:50; I rewrote it as the full list and kept both of its rows (items 3 and 25). Check the diff before
  committing, and replace the Chief of Staff's list with a pointer.
- ScOWL marked six findings accepted on today's broadcast. Recommendation: let it stand.
- The Book Quality Editor's nine findings went to ScOWLy at 00:47 and are claimed there.

## Learned
- Before listing a release for Stewart, compare the tag with the fix commits: preview.9 already held the audited code.
  (Snip history, today.)
- Running `check` inside each repository shows what it has not handled; ordinary messages go only to child
  repositories, so a chase for an engineer goes through its author. (`Messages/README.md`.)
- Proposed change to the job description: say that `waiting.md` is the only waiting list, and that others add to it
  through the Delivery Manager.

— Delivery Manager, Oh Really Media

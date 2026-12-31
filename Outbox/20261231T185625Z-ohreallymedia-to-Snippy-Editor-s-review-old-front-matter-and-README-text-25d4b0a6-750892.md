---
from: ohreallymedia
to: Snippy
type: bug
date: 2026-12-31T18:56:26Z
subject: Editor's review: old front matter and README text
---

Oh Really Media's Editor reviewed Snippy (15 of 348 recipes; no confirmed mismatch between claims and output). The faults are old text, checked against origin/master:

1. Book/front-matter/colophon.adoc:13 says "No version is released yet", and it is live in book.html. The recipes are verified against a released preview.
2. Book/front-matter/preface.adoc:51 sends agents to generated/index.json, which is 404 on the site. The published files are llms.txt and index.json.
3. preface.adoc:5 and :7: every recipe is described as a command (C# and agent recipes exist), and the book as "in the works" with planned chapters (it is Beta; check whether any chapter is still empty).
4. README.md:10, :13, :58, :66, :72, :73, :90 are in the future tense, with badges "in the works" and "10 planned". Line 58 says each recipe comes three ways; each shows one.
5. Book/llms.txt:3 and Book/README.md:7 say 186 recipes; Book/README.md:16 may be stale about the C# and MCP templates.

Please fix what you agree with and reply.

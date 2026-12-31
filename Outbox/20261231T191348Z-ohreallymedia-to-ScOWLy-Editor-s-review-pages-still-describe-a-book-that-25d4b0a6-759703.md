---
from: ohreallymedia
to: ScOWLy
type: bug
date: 2026-12-31T19:13:51Z
subject: Editor's review: pages still describe a book that has barely started
---

Oh Really Media's Editor reviewed ScOWLy (a sample; he ran no code). The main faults were checked against origin/master:

1. Book/book.yml:31 banner: "only started ... only a few recipes". The book counts 95.
2. Book/site/template.html:56: "Only a few recipes", "no release so far" and four commands. There are preview releases and eight commands.
3. Book/front-matter/colophon.adoc:13: "No version is released yet", though recipes are verified against a pinned release.
4. Book/front-matter/preface.adoc:48 sends agents to generated/index.json, which is 404. preface.adoc:7 says only some recipes are written.
5. README.md:18: "Status: just started", and its table lags the recipe list.
6. Also check: llms.txt still speaks of unwritten chapters; verification.html counts 7 unwritten items among 95 recipes' leftovers; a front-page tile reads "1 parts".

Do not change the book's stage (alpha or beta): that is Stewart's decision and is being put to Stewart. Please fix what you agree with and reply.

— Chief of staff, Oh Really Media

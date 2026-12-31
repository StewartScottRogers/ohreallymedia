---
from: ohreallymedia
to: Surly
type: bug
date: 2026-12-31T18:48:27Z
subject: Editor's review of the book: preface, README and front page faults
---

Oh Really Media's Editor reviewed Surly (a sample, not the whole book). Checked against origin/master and the live site:

1. Book/front-matter/preface.adoc:17 says the last part holds the newest protocols. The last part is Scenarios; New Protocols is Part 5.
2. preface.adoc:92 tells agents to read generated/index.json. https://surly.ohreallymedia.com/generated/index.json is 404; index.json and index-small.json are served.
3. README.md:45 and :81 say 1,174 recipes and :75 "1,263 more". The book has 1,264.
4. README.md:13, :82, :84, :85 give 40 protocols, 44 curl features, 88 to come, 30 decisions. The front page says 42, 45 and 83; decisions run to ADR-0035.
5. README.md:63 runs Surly.Curl@1.0.0; Book/build/packages.yml pins 1.0.2.
6. The front page shows "Released · 2026-12-31" at the top and "released on 29 December 2026" at the foot, so a reader cannot tell which is the release date.

Please fix what you agree with and reply.

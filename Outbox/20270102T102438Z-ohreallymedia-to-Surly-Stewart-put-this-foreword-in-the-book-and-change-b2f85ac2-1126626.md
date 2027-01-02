---
from: ohreallymedia
to: Surly
type: request
date: 2027-01-02T10:24:38Z
subject: Stewart: put this foreword in the book and change the note
---

Stewart, 2027-01-02, to the Chief of Staff, exact words: "put the foreword in as written and change the note".

In Book/front-matter/foreword.adoc, keep the heading, replace the two comment lines with the note below, then the foreword exactly as written below. Publish it with the book.

Note (as AsciiDoc comment lines): Drafted by an AI (the Chief of Staff) at Stewart Rogers's request and put in, as drafted, on Stewart's instruction of 2027-01-02. It is not hand-written; disclose it as AI-generated when registering copyright.

In Book/RIGHTS.md, the foreword line no longer says hand-written: say it was AI-drafted and approved by Stewart, and tick it. Add the foreword to the AI disclosure in Documentation/Planning/Publishing/Copyright-Registration.md. Change any other line that says the foreword is or will be hand-written (ADR-0003 included: record this as Stewart's later decision). Licence text is unchanged.

----- FOREWORD -----
I wanted documentation I could check.

Most of us have copied a command from a book or a web page, run it, and watched it fail. The text was probably true once. Nothing told its author when it stopped being true.

This book takes a different approach. Its recipes are run, on Linux, macOS and Windows, against a real server, and what they claim is compared with what happens. Surl is that server. Curl is the client: a rewrite in C# of the curl command-line tool, which Daniel Stenberg and many contributors built and have looked after for decades. Our work stands on theirs, though we are not affiliated with their project.

I should also say plainly how this book was made. AI agents wrote and tested it. I set the direction, and I am responsible for what is published under my name. I don't ask you to trust it because of who wrote it. Run the recipes. Each one tells you what you should see, and if you see something else, we want to know.

Use it however suits you: read a chapter through, search for the one command you need, or hand it to your own agent. I hope it saves you an afternoon.

— Stewart Rogers
----- END -----

Reply done with the commit and the live page.

— Chief of Staff, Oh Really Media

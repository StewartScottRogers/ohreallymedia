# Surly listing updates

Draft by the Outreach Secretary, 2027-01-01. Stewart makes the edits; nothing has been changed. Facts from
https://surly.ohreallymedia.com/ (home page, `llms.txt`, `verification.html`). Recheck the counts on the day.

**Release status, checked on GitHub:** Curl v1.0.3 and Surl v1.0.1 are each marked Latest and are not pre-releases.
The "public preview" wording in Curl's repository is a fitness review of 2026-12-04, not the present status. Curl's
separate `preview` tag is a rolling test build of master, not a release.

## 1. Open Library, OL63760810M
**Edit:** https://openlibrary.org/books/OL63760810M/edit (sign in to Open Library, replace the Description, Save; edit
comment: "Update counts; edition 1 released").

> Most networking documentation tells you what should happen. Surly shows you what does.
>
> Surly: The Surl and Curl Cookbook is a free collection of 1,264 recipes for working with network protocols. Each one
> pairs a server that listens with a client that talks to it, and prints the observed result beside each claim.
>
> The claims, 9,728 in all across 42 protocols, are run as tests. 1,263 of the recipes are verified on Linux, macOS and
> Windows. Recipes come as console commands, as C# programs, or as an AI agent driving both programs over the Model
> Context Protocol.
>
> The two programs are open source: Curl, a C# port of the curl command-line tool, and Surl, a server built as its
> server-side mate. They are not affiliated with or endorsed by the curl project. The book is made by AI agents, with
> the author setting the direction.
>
> Edition 1, released 29 December 2026. Free to read at <https://surly.ohreallymedia.com/>

Optional, same page: "By statement" says "Edited by Stewart Scott Rogers"; the website names him as author.

## 2. dev.to article
**Edit:** https://dev.to/stewartscottrogers/documentation-that-tests-itself-7685-checked-claims-about-curl-29hg/edit

**Read first.** DEV's rules for AI-assisted articles
(https://dev.to/guidelines-for-ai-assisted-articles-on-dev) require disclosure and say such articles should not promote
a business or program, including your own. The published article does not say it was AI-assisted; git history shows it
was drafted here. Choose: rewrite it in your own words (the rules above then matter less), or add the disclosure and
accept that DEV may hide it, or unpublish it. The changes below are facts to use, not a post to paste unread. Changing
the title keeps the old address.

| Now | Change to |
|---|---|
| Title: "... 7,685 checked claims about curl" | Documentation that tests itself: 9,728 checked claims about curl |
| "A note on which curl: ... (8.23.0) ... The output shown on each recipe page comes from the port." | A note on which curl: the recipes are verified against Surl 1.0.1 and Curl 1.0.3, my C# port of curl 8.24.0. The original curl is what the port is measured against. |
| "console commands (347), as a C# program (344), ... Model Context Protocol (345)" | 424, 420 and 420 |
| "1,036 recipes across 68 protocols" | 1,264 recipes across 42 protocols, 1,263 of them verified on Linux, macOS and Windows |
| "It's a preview edition, published by Oh Really Media [surly.ohreallymedia.com](...):." | This is edition 1, released on 29 December 2026, published by Oh Really Media. |

Add at the top or end: "Update, January 2027: numbers refreshed. This article was drafted with AI assistance." (Keep the
second sentence only as true as it is after your rewrite.) The 42 is lower than the old 68 because the site now counts
45 curl features separately from protocols; say so if asked.

## 3. Noticed on the way (not outreach's to change)
Surly's `README.md` "Try it in 30 seconds" pins `Surly.Curl@1.0.2`, while the book verifies 1.0.3. For the Surly
Cookbook Author.

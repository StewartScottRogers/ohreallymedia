# Launch post drafts (Phase 3)

Status: DRAFTS, except sections 2 and 4b, which are posted. Each is posted by Stewart, under his own accounts.
Facts checked against https://surly.ohreallymedia.com/ on 2026-12-13: 1,178 recipes, 9,068 checked claims,
40 protocols and 44 more curl features, six parts; 396 recipes for the console, 391 in C#, 391 driven by an AI agent over MCP;
verified on Windows, Linux and macOS. The output on recipe pages comes from the .NET port, Curl 0.4.0-preview.23,
and the pages say so: "Curl (the .NET port of curl 8.23.0)".
Sections 2 and 4b were posted on 2026-12-10 and keep that day's numbers; their "68 protocols" counted curl features
as protocols, which the book now lists apart.
Counts change as the book grows: re-check them on the Surly home page the day you post.

**Pace note, in every post (Stewart, 2026-12-10):** Surl, Curl and Surly are built by a dark factory, AI
agents working with little to no human intervention, and change at the speed of AI, so they will likely have moved
on before anyone reads the post. Each post says so, and points
to the live pages for current numbers and versions.

Order: Show HN first (biggest reach, needs you present for ~3 hours), then dev.to a few days later,
then Reddit, then the agent community. One place per day at most.

How the testing works (Stewart, 2026-12-10): Stewart tests **both** clients against Surl.
**The original curl, written in C, is the golden copy**: it is the reference for what is right.
**Curl, Stewart's C# port on .NET 10, is derived from it** and is checked against the same recipes.
Both matter. Every draft below says this up front, because "which curl?" is the first thing readers ask.

Expect these follow-up questions. Answers, from Stewart (2026-12-10) and the Surl and Surly repos:
- **"The page says curl 8.23.0, but your port is 0.4.0-preview?"** The output printed on each recipe page
  comes from the .NET port, Curl 0.4.0-preview.23 (Stewart, 2026-12-10; Surly `Book/build/pins.yml`).
  8.23.0 is the version of the original C curl it is derived from, the golden copy. The pages now say
  this themselves.
- **"So the server is only tested by your own client? That's circular."** No. The original C curl is the
  golden copy, pinned by path and SHA-256 (Surl README, ADR-0003). Surl is right when the original completes
  the exchange; the port is never used to validate Surl. Where the port and the original disagree, the
  original is right.
- **Naming:** why the port is called Curl, and its relationship to the curl project. (Answer still needed.)

**Label fixed 2026-12-10** (Surly commit 2c237688, live): recipe pages now say "Verified against surl 0.1.18,
Curl (the .NET port of curl 8.23.0)", and the home page says "the pinned releases, surl 0.1.18 and Curl
0.4.0-preview.16 (the .NET port of curl 8.23.0)". Cause was `Book/build/verify.py` recording `curl --version`,
which the drop-in port prints exactly like the original. The JSON for agents keeps the raw "curl": "8.23.0".

---

## 1. Show HN

**Where:** https://news.ycombinator.com/submit. Weekday, 8 to 10 a.m. US Eastern.
**Title** (HN limit 80 characters):

```
Show HN: Surly – 1,178 network recipes that print the proof beside each claim
```

**URL:** `https://surly.ohreallymedia.com/`

**First comment** (post it yourself right after submitting):

```
Hi HN, I'm Stewart. Surly is a free cookbook of network recipes where every claim is a test.

Each recipe puts a server (Surl) face to face with a client (Curl), runs both, and prints the
observed result beside each sentence it backs up. Both are mine, open source, in C# on .NET 10:
Surl is a server built to answer every scheme curl can request, and Curl is my port of the
curl command line, derived from the original. I test both against Surl: the original C curl
(8.23.0) is the golden copy that decides what's right, and my port is the new one, checked
against it. The output printed on each recipe page comes from my port.
CI runs all 9,068 claims on Windows, Linux and macOS, and a recipe is only marked verified when
every claim passes.

Example: "Choosing the HTTP Version" claims that over HTTP/2 the status line has no reason phrase
and header names are lower-case. The check is `curl -s -I --http2-prior-knowledge ...`, and the
page shows the output it matched.
https://surly.ohreallymedia.com/recipes/http-choose-the-http-version.html

It covers 40 protocols, from HTTP and FTP through SSH, the mail protocols, WebSocket, LDAP and
message brokers to DICT and Gopher. Each recipe is also published as JSON (servers, commands,
timeouts, expected results), so the same corpus works as a conformance suite: point SURLY_CURL
at another build and run verify.py.

A note on pace: all three projects are built by a dark factory, AI agents working with little
to no human intervention, so they change at the speed of AI and will likely have moved on by
the time you read this. The numbers above are from
today; the live pages always show the current ones.

It's a preview edition. Text is CC BY-ND, code Apache 2.0. I'd especially like to hear where
a recipe is wrong or unclear.
```

**Notes:** answer every comment for the first few hours; don't ask anyone for upvotes (HN penalizes it).

---

## 2. dev.to article

**PUBLISHED 2026-12-10:** https://dev.to/stewartscottrogers/documentation-that-tests-itself-7685-checked-claims-about-curl-29hg

**Where:** https://dev.to/new. Tags (max 4): `curl`, `testing`, `dotnet`, `documentation`.
**Canonical URL:** leave empty. A canonical URL must point to the same article published elsewhere first,
and ohreallymedia.com has no articles section yet. (If you want the canonical credit, Claude can add an
articles section to the site; publish there first, then set dev.to's canonical to that page.)

**Title:** `Documentation that tests itself: 7,685 checked claims about curl`

```markdown
Most technical documentation is written once and slowly goes wrong. A flag changes, a default
flips, a protocol detail was never quite right, and nothing tells the author.

Surly is my attempt at the opposite: a cookbook where every claim is a test.

## One recipe

Here is a whole recipe, from Part 1. The problem: you want to test a client against an HTTP/2
server without setting up TLS.

    mkdir -p site
    printf '%s\n' 'hello from surl' > site/hello.txt
    surl --directory site http://127.0.0.1:8080/ &
    curl -s -o /dev/null -w "%{http_version}" --http2-prior-knowledge http://127.0.0.1:8080/hello.txt

`surl` is a server built to answer anything curl can ask. Here it serves a folder, and curl
reports which HTTP version the answer came in: `2`.

A note on which curl: I test two clients against Surl, the original curl, written in C (8.23.0),
and Curl, my C# port derived from it. The original is the golden copy that decides what's right; the
port is the new implementation being checked. The output shown on each recipe page comes from the port. Surl and the port are mine, open source, on .NET 10.

The discussion then makes three claims, and each has a check:

1. Without a version option, an http URL is fetched over HTTP/1.1. Checked with
   `curl -s -o /dev/null -w "%{http_version}" ...`, which prints `1.1`.
2. Over HTTP/2 the status line has no reason phrase and header names are lower-case. Checked
   with `curl -s -I --http2-prior-knowledge ...`.
3. An HTTP/1.0 request is answered with an HTTP/1.1 status line and `Connection: close`.
   Checked with `curl -s -i --http1.0 ...`.

The page prints each result next to its claim, with the versions and operating systems it was
verified on and a link to the CI run.

## Why write documentation this way

- **It can't silently rot.** When a release changes behaviour, a claim fails and the recipe
  stops being marked verified.
- **Readers can trust the small print.** Lower-case HTTP/2 header names aren't the author's
  memory; they're observed output.
- **The same text is three things.** A person reads the recipe. A test runner executes it.
  An AI agent looks it up by key, protocol or option and gets one checked answer instead of a
  plausible guess.

## Three ways to run every recipe

Each recipe exists as console commands (347), as a C# program (344), or as an AI agent driving
both programs over the Model Context Protocol (345). The C# versions use `Surly.Surl.Api`,
which starts surl in-process for a .NET test suite.

## For agents and tool authors

Every recipe is also data: `recipes/<key>.json` lists its servers and their readiness
condition, commands, timeouts and expected results, described by a published JSON Schema.
`llms.txt` and `index.jsonl` are the entry points. Because the cases are just data, the corpus
doubles as a conformance suite: point `SURLY_CURL` or `SURLY_SURL` at another build and run
`verify.py`, and every case passes or shows where your build differs.

## Read it

Surly is free to read at [surly.ohreallymedia.com](https://surly.ohreallymedia.com): 1,036 recipes across 68 protocols,
from serving one file up to Kafka, gRPC and end-to-end scenarios. It's a preview edition,
published by Oh Really Media (https://www.ohreallymedia.com). Corrections are very welcome.

One caution: Surl, Curl and Surly are built by a dark factory, AI agents working with little to
no human intervention, so they change at the speed of AI.
By the time you read this, the counts and versions above have likely moved on; the book's home
page always shows the current ones, and every recipe page names the versions it was verified
against.
```

---

## 3. Reddit

Read each subreddit's rules on self-promotion first; several require a participation history.
Say you're the author in the first line. Post the text, not just a link.

### r/dotnet

**Title:** `I wrote a server-side mate for curl in .NET 10, and a 1,178-recipe cookbook that tests every claim`

```
I'm the author. Two .NET 10 programs: Curl, a C# port of the curl command line, checked recipe by
recipe against the original C curl as the golden copy, and Surl, its server-side mate, built to answer every scheme curl can request (HTTP,
FTP, SSH, mail, WebSocket, LDAP, brokers and more). To document it I wrote Surly, a free
cookbook where every recipe pairs a surl with a curl and prints the observed result beside each
claim. CI runs all 9,068 claims on Windows, Linux and macOS.

The .NET parts that might interest this sub:
- Surly.Curl: the curl port as a .NET tool
- Surly.Surl.Console: surl as a .NET tool
- Surly.Surl.Api: start surl servers in-process from a test suite
- Surly.Surl.Mcp: an MCP server so an AI agent can start, list and stop surl servers

Book: https://surly.ohreallymedia.com
Source: https://github.com/StewartScottRogers/Surl

All three projects are built by a dark factory (AI agents working with little to no human
intervention) and change at the speed of AI, so expect them to have moved on from these
numbers by the time you read this.

Happy to answer questions about how the claims are verified.
```

### r/csharp

**Title:** `Spinning up real protocol servers (HTTP/2, FTP, SMTP...) inside a C# test with one API`

```
Author here. Surly.Surl.Api starts Surl protocol servers in-process from a .NET test, so a test
can talk to a real HTTP/2, FTP or mail server and stop it afterwards, with no Docker.

391 of the recipes in Surly, my free cookbook for surl and curl, are written as C# programs
that do exactly this, and every claim they make is run as a test on Windows, Linux and macOS.
(Built by a dark factory, AI agents with little to no human intervention, so it changes fast:
check the live pages for current versions.)

https://surly.ohreallymedia.com
```

(Add one short real code sample from a C# recipe before posting: pick one on the site and paste
its Solution block. Code gets far more engagement than links on r/csharp.)

---

## 4. Agent-builder community

**Where:** one of: r/LocalLLaMA, an agent framework's Discord (#showcase channels), or the MCP
community Discord. Pick the one you already read.

```
Built something for agents rather than people: a corpus of 1,178 network recipes where every
answer is checked. Each recipe is JSON (servers, commands, timeouts, expected output) behind an
llms.txt and a small index-small.json, so an agent can find a recipe by protocol, option or exit code and
run it instead of guessing curl flags. (I test both the original C curl, as the reference, and my C# port of it against Surl.) 391 recipes are written as an agent driving surl and curl
over MCP (NuGet: Surly.Surl.Mcp).

llms.txt: https://surly.ohreallymedia.com/llms.txt
Schema: https://surly.ohreallymedia.com/schema/recipe.schema.json

It's built by a dark factory, AI agents working with little to no human intervention, so it
changes at the speed of AI: read the live llms.txt rather than trusting these numbers.
```

---

## 4b. LinkedIn post

**POSTED 2026-12-10:** https://www.linkedin.com/posts/stewartscottrogers_dotnet-csharp-curl-share-7536807003449565185-5U0X/

**Where:** your LinkedIn feed (Start a post). Weekday morning, your time. Put the link in the post itself;
LinkedIn shows a preview card for the first link. Each paragraph on one line, so it pastes cleanly.

```
I've published Surly: The Surl and Curl Cookbook, a free book of 1,036 network recipes where every claim is a test.

Each recipe runs a server and a client face to face and prints the observed result beside the sentence it backs up. 7,685 claims are checked on Windows, Linux and macOS, across 68 protocols, from HTTP and FTP to SSH, mail, WebSocket and LDAP.

Behind it are two open-source C# programs on .NET 10: Surl, a server built to answer every request curl can make, and Curl, my port of the curl command line. The original curl, written in C, is the golden copy; my port is checked against it.

The same recipes are written for three readers: people, test runners, and AI agents, which can look one up by protocol or option and run it instead of guessing.

All three projects are built by a dark factory, AI agents working with little to no human intervention, so they change at the speed of AI. The numbers above are from today.

Read it free: https://surly.ohreallymedia.com

Published by Oh Really Media, my new imprint for coding cookbooks for people and AI agents: https://www.ohreallymedia.com

#dotnet #csharp #curl #testing #AI
```

"My new imprint" assumes Oh Really Media is yours and new; change it if not.

## 5. Product Hunt

Skip for now, as the plan says: better when there is a second title.

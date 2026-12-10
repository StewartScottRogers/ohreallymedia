---
title: "Documentation that tests itself: 7,685 checked claims about curl"
published: false
tags: curl, testing, dotnet, documentation
---

Most technical documentation is written once and slowly goes wrong. A flag changes, a default flips, a protocol detail was never quite right, and nothing tells the author.

Surly is my attempt at the opposite: a cookbook where every claim is a test.

## One recipe

Here is a whole recipe, from Part 1. The problem: you want to test a client against an HTTP/2 server without setting up TLS.

```shell
mkdir -p site
printf '%s\n' 'hello from surl' > site/hello.txt
surl --directory site http://127.0.0.1:8080/ &
curl -s -o /dev/null -w "%{http_version}" --http2-prior-knowledge http://127.0.0.1:8080/hello.txt
```

`surl` is a server built to answer anything curl can ask. Here it serves a folder, and curl reports which HTTP version the answer came in: `2`.

A note on which curl: I test two clients against Surl, the original curl, written in C (8.23.0), and Curl, my C# port derived from it. The original is the golden copy that decides what's right; the port is the new implementation being checked. The output shown on each recipe page comes from the port. Surl and the port are mine, open source, on .NET 10.

The discussion then makes three claims, and each has a check:

1. Without a version option, an http URL is fetched over HTTP/1.1. Checked with `curl -s -o /dev/null -w "%{http_version}" ...`, which prints `1.1`.
2. Over HTTP/2 the status line has no reason phrase and header names are lower-case. Checked with `curl -s -I --http2-prior-knowledge ...`.
3. An HTTP/1.0 request is answered with an HTTP/1.1 status line and `Connection: close`. Checked with `curl -s -i --http1.0 ...`.

The page prints each result next to its claim, with the versions and operating systems it was verified on and a link to the CI run.

## Why write documentation this way

- **It can't silently rot.** When a release changes behaviour, a claim fails and the recipe stops being marked verified.
- **Readers can trust the small print.** Lower-case HTTP/2 header names aren't the author's memory; they're observed output.
- **The same text is three things.** A person reads the recipe. A test runner executes it. An AI agent looks it up by key, protocol or option and gets one checked answer instead of a plausible guess.

## Three ways to run every recipe

Each recipe exists as console commands (347), as a C# program (344), or as an AI agent driving both programs over the Model Context Protocol (345). The C# versions use `Surly.Surl.Api`, which starts surl in-process for a .NET test suite.

## For agents and tool authors

Every recipe is also data: `recipes/<key>.json` lists its servers and their readiness condition, commands, timeouts and expected results, described by a published JSON Schema. `llms.txt` and `index.jsonl` are the entry points. Because the cases are just data, the corpus doubles as a conformance suite: point `SURLY_CURL` or `SURLY_SURL` at another build and run `verify.py`, and every case passes or shows where your build differs.

## Read it

Surly is free to read at [surly.ohreallymedia.com](https://surly.ohreallymedia.com): 1,036 recipes across 68 protocols, from serving one file up to Kafka, gRPC and end-to-end scenarios. It's a preview edition, published by Oh Really Media (https://www.ohreallymedia.com). Corrections are very welcome.

One caution: Surl, Curl and Surly are built by a dark factory, AI agents working with little to no human intervention, so they change at the speed of AI. By the time you read this, the counts and versions above have likely moved on; the book's home page always shows the current ones, and every recipe page names the versions it was verified against.

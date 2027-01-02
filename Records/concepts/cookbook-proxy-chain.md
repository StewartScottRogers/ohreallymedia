# Who is the client really: addresses, schemes and hosts behind proxies
Status: Recommended, rank 5
Category: Coding Cookbooks
Recorded: 2027-01-01 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

Bank idea networking-115.

## Software

New. A local chain of proxies in any order, and a checker that shows what the application sees through Forwarded, X-Forwarded-* and PROXY protocol, and flags settings a client can spoof.

## Original and licence

No program is ported.

## What building it takes (estimate)

Medium. Chain host, header and PROXY protocol handling, an echo application per framework, checker; roughly 40 to 70 files. Rough agent effort: 2 weeks, more with real nginx and HAProxy cases.

## The cookbook

One hop, two hops, the rightmost-address rule, trusted lists, HTTPS ended early, rate limits and logs keyed on the wrong address.

## Who it is for

Developers and operators who put an application behind a proxy. Demand unmeasured.

## Why Oh Really Media

Surly records what a proxy passed on, and Curl and Surl handle proxies. Their PROXY protocol support was not checked.

## How each claim is run or checked

Exact headers and addresses at the application, on loopback.

## Main risk

A narrow subject: possibly a long article or a part of a networking book.

## What I checked (2027-01-01)

HopFence, https://github.com/hellonullen/hopfence (README read; 0 stars, licence not identified by GitHub): tests an application's handling of forwarded headers for ASP.NET Core and Express; no PROXY protocol or chain in its check list. One search for the well-known free article on X-Forwarded-For found a link to it, not the text.

## Not checked

realclientip and similar libraries; books; demand.

Rescored: demand 4 to 3.

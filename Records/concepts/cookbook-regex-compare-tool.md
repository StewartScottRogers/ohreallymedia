# A tool that runs one pattern on many engines, and regular expressions that differ
Status: Held
Category: Coding Cookbooks
Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

## Software

New. One command runs a pattern and input on .NET, Python, JavaScript, Go, Rust, Java, PCRE2 and grep and shows disagreements.

## Original and licence

No program is ported. Nearest seen: rgx (https://docs.rs/crate/rgx-cli , search summary only, licence not checked), which tests Rust-side engines.

## What building it takes

Medium to large: a runner per language, and every runtime installed or containerised.

## What people get that they do not have now

Real results from each engine side by side.

## The cookbook

Task recipes with a pattern that agrees everywhere, building on Snip's Go and Rust regex work.

## Main risk

Regular Expressions Cookbook (O'Reilly) already compares flavours, and the runtimes make the tool heavy. Held.

## What I checked

One web search; Snip/Shared folders.

## Not checked

Online testers; rgx's licence; demand.

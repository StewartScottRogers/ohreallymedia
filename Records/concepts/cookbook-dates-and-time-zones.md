# Dates, times and time zones without surprises
Status: Rejected
Category: Coding Cookbooks

Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Rank 5 of the second batch. Working description, not a title; names are Stewart's.

## Re-screened 2026-12-31: no software of ours

No software of ours. Fails test 0 in `criteria.md` (Stewart's rule of 2026-12-31). Status before: Recommended. The record below is kept as history.
Carried into a software-plus-book concept: `cookbook-date-tools-port.md` (see its status there).

## Concept

Recipes for the cases that break: clock changes, repeated and missing hours, month ends, recurring meetings, storing and comparing, parsing. Each in several languages and in SQL.

## Who it is for

Any developer who schedules, bills or reports by date.

## Why Oh Really Media

Weak. The evidence is the company's recipe format and ScOWL-Nest's engines; no repository holds a body of date lessons that I found.

## How each claim is run or checked

Fixed input instants and a pinned time zone database; CI asserts each output in each language.

## What it needs

Pinned runtimes and zone data, a knowledgeable author. Effort: medium.

## Main risk

Nothing sets ours apart strongly: many language cookbooks have a date chapter (for example https://www.oreilly.com/library/view/java-cookbook-4th/9781492072577/ch06.html) and there is a PHP book, https://phparch.com/books/phparchitects-guide-to-date-and-time-programming .

## What I checked

One web search; no language-neutral recipe book appeared, which is not proof there is none.

## Not checked

Contents of the books; Nest datasets for date cases; demand.

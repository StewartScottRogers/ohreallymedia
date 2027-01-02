# Site messaging, page wording and search text, 2027-01-01

From the Marketing Manager, to the Chief of Staff. The Web Developer made every change below in the website's working copy. Nothing is committed, pushed or published, and nothing was sent outside the repositories.

## What was wrong

A first-time visitor, a search snippet or an AI agent reading `llms.txt` could not tell from the home, catalog and About pages:

1. what each book is about (the home page showed titles and stages only, the catalog a tagline only);
2. that every cookbook is about open-source programs we build ourselves;
3. that the programs are C# on .NET (the books' search descriptions did not say so);
4. that recipes come in three forms: a command, a C# program, or an AI agent over the Model Context Protocol.

The ideas page also said two things that stopped being true today (from the Publishing Business Development Manager's report of 2027-01-01).

## What changed

| Page | Change | For whom, and why |
|---|---|---|
| Home | The lede adds "Each cookbook is about open-source programs we build ourselves". The search description now says "for our own open-source .NET programs". Each book on the shelf shows its tagline under its title. | A first-time visitor sees what each book is about without clicking. |
| Catalog | Heading "Catalog of coding cookbooks", a lede that states the rule, and each card now carries the book's summary with its counts. New search description. | Someone choosing a book; search engines get text on a page that had almost none. |
| About | Heading "About Oh Really Media". New sections "What we publish" (the rule, and a list of the books made from the catalog) and "Who it is for". The source link reads "ohreallymedia on GitHub" instead of a bare address. | Someone deciding whether the publisher is for them. |
| Book pages, `llms.txt`, structured data | New one-line summaries that name C# and .NET. One sentence added to each description about the three forms of a recipe. Keywords: "Model Context Protocol" on all three books, "JSON" and "CSV" on Snippy. | A developer searching for a .NET tool; an AI agent reading `llms.txt`. |
| Ideas | "Reviewed so far": the concurrency idea is "Recommended", the task board and the rewrite runner are "On hold", the garbled-text port is "Rejected", each with a one-sentence reason and the date. The short list's database idea now reads "We found only narrow tools, for PostgreSQL. Ours would cover several engines and prove each grant by running the tests again." | A reader of the ideas page is no longer told a tool does not exist when it does. |

No entry was removed from the ideas page: the held and rejected ideas stay, relabelled. No third-party tool is named there. Not touched: the footer and all licence and copyright wording, titles, subtitles, taglines, stages, credits, notices, names, and the idea bank.

Files changed by hand: `build.py`, `site/site.css` (two rules), `site/catalog.json`. The build rewrote every HTML page, `llms.txt` and `sitemap.xml`. Every page changed, not only the ones above, because a book's keywords also feed the organisation's `knowsAbout` list in the structured data of every page; nine sitemap dates moved to 2027-01-01.

The new summaries:

- Surly: "1,264 executable recipes for Curl, a C# port of curl on .NET 10, and Surl, the server that answers it. Each prints the observed result beside its claim."
- Snippy: "348 executable recipes for Snip, one .NET command line for finding, searching and shaping files and data."
- ScOWLy: "104 executable recipes for ScOWL, a .NET program that puts a map of what your data means on top of the database you already have."

The counts are the ones already in the catalog; none was typed.

## Claims checked before they were made

- Open source: the licence file of Curl is the curl licence; Surl, Snip and ScOWL are MIT. All the repositories are public. The wording says the programs are open source; it does not say so of the books' prose, which is under a no-derivatives licence.
- C# on .NET 10: the repository descriptions of Curl, Surl and Snip, and the books' existing descriptions.
- Three forms of a recipe: each book's `index-small.json` has recipes marked console, csharp and mcp (Surly 424, 420, 420; Snippy 315, 22, 11; ScOWLy 56, 35, 13).
- "Checked against named releases": each book's `llms.txt` names them (surl 1.0.0 and Curl 1.0.2; snip 0.1.0-preview.6; scowl 0.4.0-preview.6).
- Ideas page: the pages of the rival tools exist and say what the Business Development report says (a behaviour recorder for command-line rewrites; a .NET port of ftfy on GitHub and nuget.org; two PostgreSQL tools for grants).
- The live home page was the same as the local build before the work began.

## How it was tested

By the Web Developer:

- `python build.py` before and after: "built 3 book(s), 11 page(s) in sitemap.xml", no SEO warning either time. Description lengths: home 154, catalog 134, Surly 152, Snippy 131, ScOWLy 150.
- `python tools/refresh_facts.py --check` wrote nothing, and each summary still starts with its count, so the daily count refresh still works.
- Headless Edge, home, catalog, About, ideas and the three book pages at 1280 and 375 pixels, light and dark; 35 screenshots, 13 opened. No sideways scroll at 375 or 320. The shelf caption was measured at seven widths with JavaScript and three without: it overlaps nothing.
- No console errors on the home, About, catalog and ideas pages. `ideas.html#security-29` opens its idea. The four links added on About answer.
- No file in `site/` still contains the two old ideas sentences.

By me: I read the whole diff of `build.py`, `site.css` and `catalog.json`, ran the build again (clean), read the new `llms.txt` lines and looked at the home page at 375 pixels and the catalog at 1280.

## Not checked

- No real phone, and no browser but headless Edge. The carousel's turning was not exercised.
- The factory, agents, org chart and recovery pages were not viewed; only three lines of structured data changed in each.
- The share cards were not regenerated: they use only the tagline, which did not change.
- Whether the new wording changes search results. There is no search data in this repository, so every "search value" above is a judgement, not a measurement.

## For the Chief of Staff to decide

1. The short list still says "Kept on 2026-12-31" above a reason rewritten today. Change the date, or leave it.
2. The Business Development report asked to replace the "Reviewed so far" list with its three recommended ideas. I kept all four and relabelled them, because removing public content is the publisher's decision. The other two recommended ideas are already in the short list above it.
3. ScOWLy's `llms.txt` says each recipe "will show" the three forms; its index already has all three. A message to the ScOWLy Cookbook Author would fix the tense.
4. Keywords now reach every page's structured data. Say if that is not wanted.

## For the publisher only (not done)

- The footer says "Copyright (c) 2026". It is legal wording, so I left it. The year may be right as the year of first publication.
- The books' own sites mark themselves free to read (`isAccessibleForFree`). This site never says "free to read online". It would be the strongest plain statement on the home page, but it touches money, so it needs the publisher's yes.

## Proposals inside the repositories (for messages to the authors, none sent)

These are the cheapest search gains left, and all are in other repositories:

1. GitHub descriptions. Snippy's still says "Coming soon" though the book is in beta with 348 recipes. ScOWLy and ScOWL have none. Surl, Curl, ScOWLy and ScOWL have no home page link and no topics. Surly's home page link points at the `github.io` address, not `surly.ohreallymedia.com`.
2. ScOWLy's own search description and keywords use another company's name ("Influenced by Palantir's ontology work; not endorsed by Palantir", keyword "Palantir ontology influence"). The credit on the page is fair; a company's name in search keywords is a claim about a real company and deserves the Chief of Staff's look.
3. Snippy's search description on this site could name the ten tools it ports (they are already named and thanked on its page). I did not do it: using other projects' names to attract searches should be approved first.

## Outreach proposals (on hold since 2026-12-13; nothing sent)

1. Surly first, as the only released book. One post where .NET and command-line developers read, leading with the sample recipe on the home page, not with the AI story. Before sending: confirm the install steps in the book's getting-started page work on a clean machine.
2. The curl project. A short, factual note that a C# port and a cookbook exist, with the non-affiliation sentence from the Surly page. Only with the publisher's approval: it concerns a real person and project.
3. Listings for `llms.txt` sites and for .NET tools. Low effort, and the site already has what they ask for. Before sending: read each listing's rules.
4. Wait with Snippy and ScOWLy until they are released: a beta or alpha book gives a first-time reader a reason to leave.

## Learned

- The books' own files (`llms.txt`, `index-small.json`) are the quickest way to check a claim about a book. Source: today's checks.
- A statement that "no tool exists" goes stale within a day. Public wording should say what we found and when, never that nothing exists. Source: the Business Development report of 2027-01-01.
- A book's `summary` must keep its count as the first word: the count refresh replaces it there. A book's keywords change every page. Source: `tools/refresh_facts.py`, `build.py`, and the Web Developer's report.
- From the Web Developer, for its notes: switch CSS transitions off before measuring in headless Edge; an iframe with `sandbox="allow-same-origin"` gives a measurable view without JavaScript; `catalog.json` has CRLF line endings.
- Proposed change to my job description: add "Check the repositories' GitHub descriptions, home page links and topics when reviewing search text". Proposed for the Web Developer's: none.

Marketing Manager

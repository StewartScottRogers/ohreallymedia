# SEO outreach plan: getting ohreallymedia.com referenced around the web

Goal: real, relevant links and mentions pointing at https://www.ohreallymedia.com/ and its book pages.
Rule for every item: only places where a developer or an AI-agent builder would actually look. No paid links,
link farms, bulk "submit to 500 directories" services or comment spam: Google ignores them at best and penalizes at worst.

Tick items off as you go. Each phase is independent; finish one before starting the next.

## Phase 1: Links you control (about 30 minutes, do first)

- [x] **GitHub: ohreallymedia repo.** Set the website to `https://www.ohreallymedia.com/`, add a description and topics
      (`publishing`, `cookbook`, `llms-txt`, `static-site`). Claude can do this with `gh repo edit`.
- [x] **GitHub: Surly repo.** Add a "Published by Oh Really Media" link to the README pointing at
      `https://www.ohreallymedia.com/books/surly.html`. Keep the existing website link to the book itself.
- [x] **GitHub profile.** Put `https://www.ohreallymedia.com/` in the Website field of your profile.
- [x] **Social profiles.** Add the site link to each profile you use (LinkedIn, X, Bluesky, Mastodon). A LinkedIn
      company page for Oh Really Media is worth creating.
      (Done: GitHub profile and LinkedIn, 2026-12-10. Still optional: LinkedIn company page, X, Bluesky, Mastodon.)
- [x] **Tell search engines these are you.** Send Claude each profile URL. They go into `publisher.seo.same_as` in
      `site/catalog.json`, then build and push.

## Phase 2: Directories that fit exactly (about 1 hour)

- [x] **free-programming-books** (EbookFoundation on GitHub, one of the most-starred repos on the site). Surly is free
      to read online, which is their main rule. Read their CONTRIBUTING page, then open a pull request adding Surly
      under the right subject (networking / HTTP). Claude can draft the PR.
      (Opened 2026-12-10: https://github.com/EbookFoundation/free-programming-books/pull/13771. Merged 2026-12-17.
      The maintainer asks for an update once Surly no longer needs the "under construction" flag.)
- [x] **llms.txt directories.** The site and Surly both ship `llms.txt`, so list both:
      - dlrust/llmstxt-site on GitHub: pull request editing `data.json`
      - llms.txt hub (thedaviddias/llms-txt-hub, the active one): opened 2026-12-10,
        https://github.com/thedaviddias/llms-txt-hub/pull/3134 (Oh Really Media + Surly). Merged 2026-12-26.
      - dlrust/llmstxt-site: skipped, abandoned since March 2025.
      - Optional later: llmstxt.app and llmstxtdirectory.org web forms.
- [x] **Awesome lists.** Look for active `awesome-dotnet`, `awesome-curl` / HTTP-tooling and `awesome-llms-txt` lists.
      Add Surly only where it fits the list's scope. One focused PR each.
      Researched 2026-12-10 (merges since 2026-09-10 in brackets):
      - [x] SecretiveShell/Awesome-llms-txt [50]: opened https://github.com/SecretiveShell/Awesome-llms-txt/pull/697
            Merged 2026-12-18.
      - [x] nyquist/awesome-networking [12]: opened https://github.com/nyquist/awesome-networking/pull/85
            Declined 2026-12-24: too early-stage. Resubmit once Surly has a release history, users or a track
            record, and name the client as Surly.Curl, not standard curl.
      - [x] punkpeye/awesome-mcp-servers [50, 99k stars]: opened https://github.com/punkpeye/awesome-mcp-servers/pull/22474
            Still open on 2026-12-26, with no maintainer response.
            (check-submission passed; Glama listing live; README backlink in Surl 68f40c3). Surl.Mcp server (NuGet Surly.Surl.Mcp, repo
            StewartScottRogers/Surl). Needs first: a glama.ai MCP listing and a backlink to it in the Surl README.
            Glama: not listed yet (checked 2026-12-10). Stewart signs in at glama.ai with GitHub and clicks
            "Add Server" with https://github.com/StewartScottRogers/Surl; personal repo, so no glama.json needed.
            Then Claude adds the badge to the Surl README and opens the PR.
      - Skipped: quozd/awesome-dotnet and thangchung/awesome-dotnet-core (no merges since 2026-03 / 2024-08,
        200+ open PRs), awesome-curl lists (tiny, dead), denji/awesome-http-benchmark (2 merges, weak fit).
- [x] **NuGet.** Skipped 2026-12-10: nuget.org marks project links nofollow, and changing them needs new
      package releases. Low value. If the Surl or Curl ports are published as packages, set each package's project URL or README link
      to the Surly page.

## Phase 3: Launch posts (about 2 hours spread over a week)

Drafts for every item: `docs/outreach/launch-posts.md` (written 2026-12-10). Each needs Stewart to post it.

Post once per place, with a different angle each time. Link to the book page, not the home page.

- [ ] **Hacker News: Show HN.** Suggested title: "Show HN: Surly – 1,178 network recipes that print the proof beside each claim".
      Post on a weekday morning US time, and stay around to answer comments.
      Blocked 2026-12-10: HN won't let a new account post. Next: email hn@ycombinator.com (draft given in chat),
      or build comment history for a week or two first. Post dev.to meanwhile.
- [x] **dev.to article.** Published 2026-12-10:
      https://dev.to/stewartscottrogers/documentation-that-tests-itself-7685-checked-claims-about-curl-29hg
      "Documentation that tests itself: how Surly checks 7,664 claims." Set the article's
      canonical URL only if the article is first published on ohreallymedia.com (no articles section yet);
      a canonical pointing at a different page is misuse.
- [ ] **Reddit.** Parked 2026-12-10: Stewart's Reddit account is new, and these subreddits remove new-account
      posts. Revisit after a few weeks of genuine commenting there.
       r/dotnet and r/csharp (the .NET 10 programs), r/programming only if the HN post does well.
      Read each subreddit's self-promotion rules first.
- [ ] **Agent-builder communities.** Parked 2026-12-10: Stewart isn't in any AI/MCP Discord, and r/LocalLLaMA needs an
      older Reddit account. Draft ready in `docs/outreach/launch-posts.md` section 4.
      One post where people build with LLMs (for example r/LocalLLaMA or an agent
      framework's Discord) about the machine-readable `llms.txt` / `index.json` design.
- [x] **LinkedIn post** (added 2026-12-10). Posted 2026-12-10:
      https://www.linkedin.com/posts/stewartscottrogers_dotnet-csharp-curl-share-7536807003449565185-5U0X/
- [ ] **Product Hunt** (optional). Better once a second title exists.

## Phase 4: Book identity (about 1 hour, plus waiting)

- [ ] **ISBN.** Skipped 2026-12-10 while Surly is a preview (free web book). Revisit for PDF/EPUB/print or a second book.
       Buy one for Surly (in the US: Bowker, myidentifiers.com). Unlocks library and bookstore listings.
      Put it in `books[].seo.isbn` in `catalog.json`; the build adds it to the structured data.
- [x] **Open Library.** Added 2026-12-10: https://openlibrary.org/books/OL63760810M (work OL47033003W).
      Linked from the site's Book structured data (`books[].seo.same_as`). Description and 20 subjects saved.
      "Read Online" link saved. Moved to its own
      author record, Stewart Scott Rogers (OL17004492A), linked from the site's Person sameAs.
- [ ] **Goodreads.** Skipped 2026-12-10 by Stewart. Ready if revisited: `docs/outreach/goodreads/` (details + PNG cover).
       Add the book through the librarian request flow and claim your author profile.
- [x] **Publication date.** Set `books[].seo.date_published` to 2026-12-09 (first day the Surly page was live), 2026-12-10.

## Phase 5: Keep it going (about 30 minutes a month)

- [ ] **Search Console > Links** and **Bing Webmaster > Backlinks**: check which of the above are counted.
- [ ] **Search Console > Performance**: see which searches bring people in, and adjust page titles to match.
- [ ] **New content = new reasons to link.** Each new book, or a short article on the site about how a recipe was
      verified, gives Phases 2 and 3 something new to post. (The site has no articles section yet; Claude can add one.)
- [ ] After each deploy: `python tools/submit_search_engines.py`.

## What Claude can do for you, and what needs you

| Claude can do | Needs you |
|---|---|
| GitHub repo settings, README links, `same_as` updates | Social profiles and logins |
| Draft every PR, post and article | Opening PRs and posting under your name |
| Add ISBN, dates and articles to the site | Buying the ISBN, Goodreads / Open Library accounts |

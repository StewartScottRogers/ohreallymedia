# Building the site

Paths in this document are from the repository root.

Plain static site. No .NET, no build output, no DLLs. The only tool is Python 3 (standard library) to regenerate pages.

- **Preview:** `python -m http.server 8000 -d site`, then open http://localhost:8000
- **Rebrand:** edit `site/theme.css` only (colours, fonts, radius, width).
- **Add a book:** add an entry to `site/catalog.json` with its `type` (the `key` of one of `book_types.types`; without one it is in the first), put its cover in `site/assets/`, run `python tools/make_images.py` (share card), then `python build.py`.
- **Publish:** the contents of `site/` are the site. Pushing to `main` deploys it to GitHub Pages at https://www.ohreallymedia.com/.
- **Caching:** `build.py` adds `?v=` and a short hash of the file to every stylesheet and script link (`asset()`), so a browser never uses the copy it kept of an older file with a newer page. Run `python build.py` after changing a `.css` or `.js` file.

Design note: the layout uses generic web patterns only. No third-party logos, names, colours or artwork.

### Home page

`build.py` writes three tabs (`HOME_TABS`): **Home**, then one for each category of book, today **Cookbooks** and **Toolsmith's Handbooks**. A category is an entry of `book_types.types` in `site/catalog.json` that has a `key`; a new one brings its own tab, its shelf on the Home tab and its section of the catalog, and a new book appears on the shelf of its `type`.

- The Home tab has the headline and sentence of `pages.index.html`, a shelf for each category with its `line`, one sample recipe (the first book that has a `sample_recipe`), how it is made, the way in for AI agents, and "What's new".
- "What's new" is worked out by the build and never typed: a line for each book with `seo.date_published`, and one for the `date` of `cookbook_shortlist`, newest first, five at most. With no dates the section is left out.
- A category's tab has its `headline` and `lede`, its shelf, and a sample from each of its books that has one.
- A category without a book shows each of its `placeholders` (`title`, an optional `subtitle`, and `status`) as a plain cover with no link, or as its `cover` (with `cover_alt`) when it has one, and `book_types.upcoming` on its tab and in the catalog. When its first book is added, the placeholders go by themselves.
- The tabs are radio buttons and the shelves are rows of covers, so both work without JavaScript. `site/shelf.js` turns every shelf into a carousel of its own (arrows, dots, arrow keys, swipe) and gives each tab an address, `#home`, `#cookbooks`, `#handbooks`, which the Back button follows. Only a shelf marked `data-turns` turns by itself and has a Pause button: the top one on the Home tab, and the one on a category's own tab. A shelf waits while its tab is closed, and none turns for a reader who asks for less motion. A shelf with one cover has no buttons.

### Easter eggs

`EasterEggs.md` lists every easter egg: its page (with `#` and the tab for one in a tab of the home page, `/#handbooks`), where it hides (with a picture in `EasterEggs/`) and the address it opens. An egg is a link with the class `egg`. `python build.py` stops with a message when the pages and that table disagree: an egg on a page or tab that is not listed, a listed page or tab without its egg, or a different address. Change both in the same change.

### [▦ Live message board](https://www.ohreallymedia.com/messages/)

*The [live message board](https://www.ohreallymedia.com/messages/) shows what the repositories tell and ask each other, and how far each message has got. It refreshes itself every few minutes.*

`build.py` writes the page. `site/messages/board.js` reads the messages from GitHub in the browser, so a new message needs no deploy. The repositories and each one's parent are in `site/messages/repositories.json`, which `board.js`, the board's filter and the factory tour's mail room all read. When a repository is added, add it there and run `python build.py`.

### [Factory tour](https://www.ohreallymedia.com/factory/)

The visitors' way in to the dark factories: the tasks being worked on now, the test results, the latest messages, the films and the books. `build.py` writes the page from `factories` in `site/catalog.json`. `site/factory/factory.js` reads the live parts in the browser, from files each factory already publishes: `status.json` on its `board` branch, `Index` on its `messages` branch, and `stats.json` and `coverage/` on its GitHub Pages site. New numbers need no deploy. When one of them cannot be read, the page keeps its text and links. A factory that publishes no `status.json` has `"has_lanes": false`: the tour links its board but shows no live rows. `account` names the README heading that tells how it works. `coverage_parts` (`name`, `path`) adds a coverage gate for a part of a factory that measures itself, such as ScOWL-Nest, the `Nest` folder of ScOWL. The home and About pages show the number of tasks being worked on.

### Recovery

`recovery.html` says how anyone downloads the factory’s repositories and its notes, how a team member sets up a computer, how the owner recovers the factory on a new computer, and what is built and tested so far. Its text is in `build.py` and every claim comes from the scripts in `Recovery/` and `Recovery/README.md`: when one of them changes, change the page with it. The list of repositories follows `site/messages/repositories.json`.

### Cookbook ideas

`ideas.html` shows the reviewed ideas (`cookbook_ideas` in `site/catalog.json`) and, under them, the idea bank in `site/ideas.json`. `python tools/copy_ideas.py <folder with the bank's *.jsonl files>` writes that file from the private bank, copying only each idea's own fields; then run `python build.py`. The build needs only `site/ideas.json`. `site/ideas.js` ranks, searches and filters in the browser, and writes every value as text.

Every idea has its own address, `ideas.html#<reference>` (for example `ideas.html#security-29`): `ideas.js` scrolls to it and opens it, also when it is past the first 25 or filtered out. The short list at the top of the page is `cookbook_shortlist` in `site/catalog.json`: its `date`, an `intro`, and for each idea its `id` and `title` (the build stops when they do not match `ideas.json`), an optional `label`, and one line each for `why` and `risk`. The score shown is worked out from `ideas.json`.

## SEO

`build.py` generates all of it from `site/catalog.json`. Edit the JSON, run `python build.py`, and read any `SEO warning:` lines it prints (title or description length, missing alt text, missing images, duplicates).

Every indexable page gets: title, meta description, canonical URL, robots meta, Open Graph and Twitter/X card tags with a 1200x630 image, favicon and app icons, and JSON-LD structured data (Organization, WebSite, the page type, BreadcrumbList, and Book on book pages). The build also writes `sitemap.xml` (a page's `lastmod` changes only when its HTML changes), `robots.txt`, `site.webmanifest`, `404.html` (noindex) and `llms.txt`.

### Settings in `site/catalog.json`

| Where | Key | What it does |
|---|---|---|
| `publisher` | `site_url` | Base of every canonical, sitemap and share URL. Must be the live address. |
| `publisher.seo` | `language`, `locale` | `<html lang>`, `og:locale`, `inLanguage`. |
| | `robots` | Robots meta for indexable pages. |
| | `favicon`, `apple_touch_icon`, `logo` | Icon paths under `site/`. `logo` is the Organization logo in search results. |
| | `default_image`, `default_image_alt` | Share image for pages without their own. |
| | `theme_color`, `background_color` | Browser UI colour and manifest colours. |
| | `twitter_site` | Your X handle, e.g. `@ohreallymedia`. Blank leaves it out. |
| | `same_as` | Your official profiles (GitHub, LinkedIn, X...). Tells search engines they are the same organization. |
| `publisher` | `email`, `editor` | Contact email, and the editor's `name` and profile `url`. Shown in the footer, on the About page, in `llms.txt` and as the Organization's editorial contact. |
| | `people.<name>` | `url` and `same_as` (profile links) for an author, used wherever that name is a book's author. |
| | `verification` | Codes from each search console: `google`, `bing`, `yandex`, `baidu`, `naver`, `pinterest`, `facebook`. Blank ones are left out. |
| | `indexnow_key` | 32 hex characters. The build publishes `<key>.txt` for IndexNow. |
| | `noindex` | Page paths to keep out of search, e.g. `["agents.html"]`. |
| | `robots_disallow` | Paths for `Disallow:` lines in `robots.txt`. |
| `pages.<file>` | `title`, `description`, `image`, `image_alt`, `noindex`, `schema` | Overrides for one page. `schema` merges extra JSON-LD into the page entity. |
| `pages.index.html` | `headline`, `lede` | The words at the top of the home page's Home tab. Without them it shows the publisher's `tagline` and `description`. |
| `books[].seo` | `same_as` | Extra pages about the book (Open Library, Goodreads) added to its `sameAs` in the structured data, without showing as buttons. |
| `books[]` | `notice`, `facts_as_of` | A short note shown under a book's facts and in `llms.txt`, and the date its counts were taken. Both optional. |
| | `sample_recipe` | One recipe shown on the home page, on the tab of the book's category (the first one also on the Home tab): `title`, `url`, `server`, `command`, `claim`, `result`, `verified` and `source`, taken from the recipe's Markdown file on the book's own site (`source`) by `tools/refresh_facts.py`; `url` is typed. Optional. |
| `machine_readable_kinds.<key>` | `label`, `description` | The link text and one sentence for each kind of file in `books[].machine_readable`, shown on the "For AI agents" page. A kind without an entry shows only its link. |
| `organization` | `intro`, `note`, `reporting_rule`, `key`, `decisions`, `chart`, `repositories_note`, `repositories` | The org chart page (`org-chart.html`) and the Organization section of `llms.txt`. Each role of `chart` has `name`, `kind` (`person` or `agent`), `role` (`main` or `sub`), `does`, `decides`, `links` (at most three) and `reports`; `reporting_rule` is a list of sentences, shown as a list under the chart. Each of `repositories` has `family` (the book it belongs with), an optional `pair` (main agents with the same `pair` stand under one line), `main` (`title`, `reports_to`, `does`, `decides`, `links`) and `groups` of sub-agent titles (each a title, or `title` with one line, `does`); the build puts its main agent in the chart under the role named in `reports_to`, before that role's own staff, with the id `repository-<name>` (and, where two repositories' main agents share a title, the repository's name after the title), and its sub-agents under it, in a folder for each group. `site/org-chart.js` turns the nested lists into a tree that works like a folder explorer: arrows that open and close (a double-click on a name does the same), the details of the chosen role in a panel (under its line on a narrow screen), "Expand all" and "Collapse all" (which leaves the first role open, so the next level stays on the page), the keys of the ARIA tree pattern, and an address such as `org-chart.html#repository-curl` that opens the tree at that role. Without it the page shows every role, its details and every sub-agent as plain nested lists. |
| `book_types` | `types`, `rule`, `upcoming` | The types of book, on the About page and in `llms.txt`: each of `types` has `name` and one sentence, `does`; `rule` is what they share; `upcoming` says what is being started. A type needs no book: it makes no book page and no catalog card. A type with a `key` is a category of the home page and the catalog, and also has `plural`, `line` (one line under its name), `headline` and `lede` (the top of its tab), `sample` (what a sample is called: `recipe` or `build`) and, optionally, `placeholders` (a list, each with `title`, an optional `subtitle` and `status`). An unknown `type` on a book stops the build. |
| `books[].seo` | the same keys, plus `keywords`, `isbn`, `date_published` | Book page overrides. `schema` merges into the Book entity. Blank values are skipped. |

### A handbook before its first chapter

A Toolsmith's Handbook of which no chapter is published has `"stage": "started"` ("Being started"; the stage is marked `unpublished` in `stages`). It is a book like the others: a shelf cover, a catalog card, its own page, a share card, and its lines in `llms.txt`, the sitemap and the structured data. It has no reader link, no counts (`facts` is empty) and no machine-readable files, and the pages say so. `books[].builds` lists what it plans, each shown as Planned: `as_of`, `source` (its outline), an `intro`, and `items` with `build`, `need`, `tool` and `state`. Once a chapter is written, give its item `"tag": "Written"` and say which are written in `progress`, which replaces "None is written yet." Copy these from the handbook's outline (`Handbook/Book/outline.md` in the repository of its tools), not from memory. While every book of a category is unpublished, `book_types.upcoming` stays on its tab, in the catalog and on the factory tour. When the first chapter is published, give the book one of the four stages below, a reader link and its counts.

### A book that isn't finished

A book is in one of four stages, in this order: `proposed` (planned, not being written yet), `alpha` (in the works), `beta` (still being tested) and `released` (finished and published). Add `"stage": "alpha"` to a book and it is marked everywhere: a ribbon on its cover, a banner on its page, and the stage in its page title, search description, share card, structured data and `llms.txt`. The daily count refresh carries on for a book that has `facts`. The wording lives once, in `stages` at the top level of `catalog.json` (`label`, `short`, `banner`, and `on_home_card` to show such books on the home page's share card); add another entry there for another stage. A stage without a `banner`, such as `released`, shows only its ribbon and label, without a warning in titles and texts. No cover file changes, so the same stage can mark any book. An unknown stage stops the build.

**Which stage a book is in** (Stewart's rule, 2026-12-28). A book is in the last stage whose line is true for it:

| Stage | A book is here when |
|---|---|
| `proposed` | It is planned, but has no recipes yet |
| `alpha` | It has recipes, but some planned chapters are missing |
| `beta` | Every planned chapter has recipes, but some checks or the program itself are not final |
| `released` | Every recipe is verified on Windows, Linux and macOS, its program is no longer a preview, and Stewart says yes |

No test decides it. Stewart may decide ahead of the line: Surly was released on 2026-12-29 while its recipes were still checked against preview releases of Surl and Curl, and its description says so. When a book reaches a new stage, its repository sends a message here, and the stage changes in the book and in `catalog.json` together.

To take the marking off, delete the book's `stage` line and leave the entry in `stages` for next time. Also update its `status`, and its summary, description and link labels where they mention the stage. Then run `python tools/make_images.py`, then `python build.py`.

### A cover with a film in it

`books[].live_cover` is optional: `picture` (an SVG or PNG with a transparent window), `film` (a silent MP4) and `film_panel_percent` (the window's left, top, width and height as percentages of the cover). Both files are loaded from the book's own site, so the pages follow that site's cover. `cover` is still needed: it shows when the book's site is down, when the reader asks for less motion, in print, and on the share card. Refresh it by hand when the design changes (`https://surly.ohreallymedia.com/cover.svg`, `https://snippy.ohreallymedia.com/cover.svg`), then run `python tools/make_images.py`.

### Book counts

`python tools/refresh_facts.py` takes a book's counts (recipes, checked claims, protocols) from its `machine_readable.index_json` and `llms_txt` and writes them into `catalog.json`; then run `python build.py`. Do not type the counts by hand. The deploy workflow does both once a day and on every push, and commits the result when a count changed, so pull before you edit. If the index cannot be read, or a count drops by more than a tenth, the old counts stay. `--check` only prints.

The same script reads a book's `sample_recipe` again from its `source`: the title, the status line, the first server, and the command, claim and printed result of the first case. So the home page follows the book when the recipe is verified again or changes. If the file cannot be read, or a part is missing, the old text stays.

### Images

`python tools/make_images.py` renders the share cards (`site/assets/social/`) and icons (`site/assets/icons/`) with headless Edge or Chrome, using the colours in `theme.css`. Run it after changing a book, the theme or `site/favicon.svg`. Set `BROWSER_PATH` if the browser is not found.

### Getting into search engines

**Scripted:** `python tools/submit_search_engines.py` gets verification codes from Google and Bing, writes them to `catalog.json`, rebuilds, commits, pushes, waits for the deploy, verifies ownership, adds the Search Console property and submits the sitemap to both, then runs IndexNow. Safe to re-run. It needs two one-time credentials in `tools/.secrets/` (ignored by git); the setup steps are at the top of the script.

**By hand**, if you would rather click through:

1. **Google Search Console** (search.google.com/search-console): add `https://www.ohreallymedia.com/` as a URL-prefix property, choose the HTML tag method, paste the `content` value into `verification.google`, build and push, then click Verify. Then Sitemaps: submit `sitemap.xml`.
2. **Bing Webmaster Tools** (bing.com/webmasters): sign in and import the site from Google Search Console, or verify with `verification.bing`. Submit `sitemap.xml`. Bing's index also feeds Yahoo, DuckDuckGo and Ecosia.
3. **IndexNow**: after each deploy, run `python tools/submit_indexnow.py` (or `--since YYYY-MM-DD` for only changed pages). Notifies Bing, Yandex, Seznam and Naver at once.
4. **Optional**: Yandex Webmaster, Naver Search Advisor and Baidu Ziyuan if you want those markets; each has a verification key above.

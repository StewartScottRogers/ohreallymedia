"""Builds the static site from catalog.json.  Run:  python build.py
Writes index.html, catalog.html, about.html, agents.html, books/<slug>.html, llms.txt.
To add a book: add an entry to catalog.json, then run this script."""
import json
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).parent / "site"
DATA = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
PUB, BOOKS = DATA["publisher"], DATA["books"]
FOOTER = ("Copyright (c) 2026 Stewart Rogers. Book text is under "
          '<a href="https://creativecommons.org/licenses/by-nd/4.0/">Creative Commons Attribution-NoDerivatives 4.0</a>; '
          'example code under the <a href="https://www.apache.org/licenses/LICENSE-2.0">Apache License 2.0</a>. '
          "Published by " + e(PUB["name"]) + ".")


def page(path, title, body, desc, current=""):
    depth = path.count("/")
    up = "../" * depth
    nav = [("catalog.html", "Catalog"), ("agents.html", "For AI agents"), ("about.html", "About")]
    links = "".join(
        f'<a href="{up}{h}"{" aria-current=page" if h == current else ""}>{t}</a>' for h, t in nav)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="stylesheet" href="{up}theme.css">
<link rel="stylesheet" href="{up}site.css">
</head>
<body>
<nav class="bar"><div class="wrap"><a class="brand" href="{up}index.html">{e(PUB['name'])}</a>{links}</div></nav>
<main class="wrap">
{body}
</main>
<footer><div class="wrap">{FOOTER}</div></footer>
</body>
</html>
"""
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def card(b, up=""):
    return (f'<a class="book" href="{up}books/{e(b["slug"])}.html">'
            f'<img src="{up}{e(b["cover"])}" alt="{e(b["cover_alt"])}">'
            f'<div class="info"><h3>{e(b["title"])}: {e(b["subtitle"])}</h3>'
            f'<p>{e(b["tagline"])}</p></div></a>')


grid = '<div class="grid">' + "".join(card(b) for b in BOOKS) + "</div>"

# Home
page("index.html", PUB["name"] + ": " + PUB["tagline"], f"""
<section class="hero">
<h1>{e(PUB['tagline'])}</h1>
<p class="lede">{e(PUB['description'])}</p>
<p class="cta"><a href="catalog.html">Browse the catalog</a><a class="alt" href="agents.html">For AI agents</a></p>
</section>
<h2>Catalog</h2>
{grid}
""", PUB["description"])

# Catalog
page("catalog.html", "Catalog | " + PUB["name"], f"""
<section class="hero"><h1>Catalog</h1><p class="lede">Every title from {e(PUB['name'])}.</p></section>
{grid}
""", "Catalog of coding cookbooks from " + PUB["name"], "catalog.html")

# Book pages
for b in BOOKS:
    facts = "".join(f'<div class="fact"><b>{e(f["value"])}</b><span>{e(f["label"])}</span></div>' for f in b["facts"])
    buttons = "".join(
        f'<a{"" if l.get("primary") else " class=alt"} href="{e(l["url"])}">{e(l["label"])}</a>' for l in b["links"])
    mr = "".join(f'<li><a href="{e(u)}">{e(k)}</a></li>' for k, u in b["machine_readable"].items())
    page(f"books/{b['slug']}.html", f"{b['title']}: {b['subtitle']} | {PUB['name']}", f"""
<p class="crumbs"><a href="../catalog.html">Catalog</a> / {e(b['title'])}</p>
<section class="title-block">
<img src="../{e(b['cover'])}" alt="{e(b['cover_alt'])}">
<div>
<span class="tag">{e(b['status'])}</span>
<h1>{e(b['title'])}</h1>
<p class="lede">{e(b['subtitle'])}. {e(b['tagline'])}</p>
<p>{e(b['description'])}</p>
<div class="facts">{facts}</div>
<p class="cta">{buttons}</p>
<p>By {e(b['author'])}. {e(b['license'])}</p>
</div>
</section>
<h2>Machine-readable files</h2>
<div class="card"><ul>{mr}</ul></div>
""", b["summary"])

# About
page("about.html", "About | " + PUB["name"], f"""
<section class="hero"><h1>About</h1>
<p class="lede">{e(PUB['name'])} publishes coding cookbooks: reference books for people and AI agents.</p></section>
<div class="cols">
<div class="card"><h3>Executable</h3><p>Examples are meant to be run, not just read.</p></div>
<div class="card"><h3>Checked</h3><p>Claims are verified, and the observed result is printed next to each one.</p></div>
<div class="card"><h3>Open to machines</h3><p>Each title ships plain-text and JSON files so agents can use it directly.</p></div>
</div>
<p>Source: <a href="{e(PUB['github'])}">{e(PUB['github'])}</a></p>
""", PUB["description"], "about.html")

# Agents
page("agents.html", "For AI agents | " + PUB["name"], f"""
<section class="hero"><h1>For AI agents</h1>
<p class="lede">Start from <code>llms.txt</code> or <code>catalog.json</code>. Both list every title and where its machine-readable files live.</p></section>
<pre>{e(PUB['site_url'])}llms.txt
{e(PUB['site_url'])}catalog.json</pre>
""", "Machine-readable entry points for " + PUB["name"], "agents.html")

# llms.txt
lines = [f"# {PUB['name']}", "", f"> {PUB['description']}", "", "## Titles", ""]
for b in BOOKS:
    lines.append(f"- [{b['title']}: {b['subtitle']}]({PUB['site_url']}books/{b['slug']}.html): {b['summary']}")
    for k, u in b["machine_readable"].items():
        lines.append(f"  - {k}: {u}")
lines += ["", "## Catalog data", "", f"- [catalog.json]({PUB['site_url']}catalog.json)", ""]
(ROOT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")
print("built", len(BOOKS), "book(s)")

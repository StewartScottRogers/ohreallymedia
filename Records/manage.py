"""The private page for managing book ideas. Run: python manage.py, then open http://127.0.0.1:8790/

It reads concepts/*.md and writes your decisions back into them. It listens on this computer only.
"""
import datetime
import html
import pathlib
import re
import sys
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import bank

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).parent)
PORT = 8790
HOSTS = {f"127.0.0.1:{PORT}", f"localhost:{PORT}"}
STATUSES = ["Approved", "Recommended", "Held", "Rejected"]


def field(lines, name, default):
    return next((line.split(":", 1)[1].strip() for line in lines if line.startswith(name + ":")), default)


def load_ideas():
    ideas = []
    for path in sorted((ROOT / "concepts").glob("*.md")):
        if path.name == "criteria.md":
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        status = field(lines, "Status", "Held")
        rank = re.search(r"rank (\d+)", status)
        outline = ROOT / "outlines" / path.name.split("-", 1)[1]
        ideas.append({
            "file": path.name,
            "title": lines[0].lstrip("# ").strip(),
            "status": next((s for s in STATUSES if status.startswith(s)), "Held"),
            "status_text": status,
            "rank": int(rank[1]) if rank else 99,
            "category": field(lines, "Category", "Coding Cookbooks" if path.name.startswith("cookbook-") else "Not cookbooks"),
            "details": "\n".join(l for l in lines[1:] if not l.startswith(("Status:", "Category:"))).strip(),
            "outline": outline.read_text(encoding="utf-8") if outline.exists() else "",
        })
    return ideas


def decide(file, status, category, note):
    path = ROOT / "concepts" / file
    if file not in {idea["file"] for idea in load_ideas()} or status not in STATUSES:
        raise ValueError("unknown idea or status")
    category = " ".join(category.split())
    note = " ".join(note.split())
    lines = path.read_text(encoding="utf-8").splitlines()
    today = datetime.date.today().isoformat()
    old_status = field(lines, "Status", "Held")
    new_status = old_status if old_status.startswith(status) else f"{status} (Stewart, {today})"
    kept = [l for l in lines[1:] if not l.startswith(("Status:", "Category:"))]
    header = [lines[0], f"Status: {new_status}"] + ([f"Category: {category}"] if category else [])
    if "## Stewart's decisions" not in kept:
        kept += ["", "## Stewart's decisions"]
    kept.append(f"- {today}: {status}" + (f". {note}" if note else ""))
    path.write_text("\n".join(header + kept) + "\n", encoding="utf-8")


def render(ideas):
    e = html.escape
    sections = []
    categories = sorted({i["category"] for i in ideas}, key=lambda c: (c != "Coding Cookbooks", c))
    for category in categories:
        cards = []
        in_category = [i for i in ideas if i["category"] == category]
        for idea in sorted(in_category, key=lambda i: (STATUSES.index(i["status"]), i["rank"], i["title"])):
            options = "".join(f'<option{" selected" if s == idea["status"] else ""}>{s}</option>' for s in STATUSES)
            outline = f'<h4>Outline</h4><pre>{e(idea["outline"])}</pre>' if idea["outline"] else ""
            cards.append(f'''<details data-status="{idea["status"]}">
<summary><span class="tag {idea["status"]}">{idea["status"]}</span> {e(idea["title"])}</summary>
<pre>{e(idea["details"])}</pre>{outline}
<form method="post"><input type="hidden" name="file" value="{e(idea["file"])}">
<label>Decision <select name="status">{options}</select></label>
<label>Category <input name="category" value="{e(category)}" list="categories"></label>
<label class="wide">Why <input name="note" placeholder="your reason; the Cookbook Acquisitions Editor learns from it"></label>
<button>Save</button></form></details>''')
        sections.append(f"<section><h2>{e(category)} ({len(in_category)})</h2>{''.join(cards)}</section>")
    filters = "".join(f'<button type="button" data-show="{s}">{s} ({sum(i["status"] == s for i in ideas)})</button>'
                      for s in STATUSES)
    datalist = "".join(f'<option value="{e(c)}">' for c in categories)
    return f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Book ideas (private)</title><style>
:root{{color-scheme:light dark}}body{{font:16px/1.5 system-ui,sans-serif;max-width:52rem;margin:2rem auto;padding:0 1rem}}
details{{border:1px solid #8886;border-radius:6px;padding:.6rem 1rem;margin:.5rem 0}}summary{{font-weight:600;cursor:pointer}}
pre{{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}}form{{display:flex;flex-wrap:wrap;gap:.6rem}}.wide{{flex:1 1 100%}}.wide input{{width:80%}}
.tag{{font-size:.75rem;border:1px solid;border-radius:4px;padding:0 .35rem;margin-right:.4rem}}.Approved{{color:#1a8f3c}}.Recommended{{color:#d9702a}}.Rejected{{opacity:.6}}
button{{font:inherit;cursor:pointer}}nav button{{margin:0 .3rem .3rem 0}}</style>
<p><a href="/bank"><b>Idea bank</b></a> · <a href="/chart">My org chart</a></p><h1>Book ideas</h1><p><b>Private.</b> Open an idea, choose a decision, say why, save.</p>
<nav><button type="button" data-show="">All ({len(ideas)})</button>{filters}</nav>
<datalist id="categories">{datalist}</datalist>{"".join(sections)}
<script>document.querySelectorAll("[data-show]").forEach(b => b.onclick = () =>
document.querySelectorAll("details").forEach(d => d.hidden = !!b.dataset.show && d.dataset.status !== b.dataset.show));</script></html>'''


def private_documents():
    return [ROOT / "waiting.md", ROOT / "assignments.md", *sorted(ROOT.glob("outlines/*.md")),
            *sorted(ROOT.glob("notes/*.md")), *sorted(ROOT.glob("work/*/*.md"))]


def link(path):
    name = path.relative_to(ROOT).as_posix()
    new = " <b>new</b>" if time.time() - path.stat().st_mtime < 86400 else ""
    return f'<a href="/view?f={urllib.parse.quote(name)}">{html.escape(path.stem.replace("-", " "))}</a>{new}'


def shell(title, body):
    return f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><style>:root{{color-scheme:light dark}}body{{font:16px/1.5 system-ui,sans-serif;max-width:46rem;margin:2rem auto;padding:0 1rem}}
pre{{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}}li{{margin:.3rem 0}}</style>
<p><a href="/bank">Idea bank</a> · <a href="/chart">My org chart</a> · <a href="/">Book ideas</a> · <a href="https://www.ohreallymedia.com/org-chart.html">Public org chart</a></p>{body}</html>'''


def render_chart():
    """Stewart's view: what is waiting on them, then each title's private work. Nothing here is public."""
    waiting = ROOT / "waiting.md"
    text = waiting.read_text(encoding="utf-8") if waiting.exists() else "Nothing is waiting."
    files = lambda pattern: "".join(f"<li>{link(p)}</li>" for p in sorted(ROOT.glob(pattern)))
    titles = {
        "Chief of Staff": files("assignments.md") + files("work/Chief of Staff/*.md"),
        "Book Quality Editor": files("work/Book Quality Editor/*.md") + files("notes/editor.md"),
        "Marketing Manager": files("work/Marketing Manager/*.md") + files("notes/marketing.md"),
        "Web Developer": files("work/Web Developer/*.md") + files("notes/web-developer.md"),
        "Publishing Business Development Manager": '<li><a href="/">All book ideas</a></li>' + files("notes/business-development.md"),
        "Cookbook Acquisitions Editor": '<li><a href="/">Cookbook ideas</a></li>' + files("outlines/*.md") + files("notes/cookbook-acquisitions-editor.md"),
    }
    rows = "".join(f"<h3>{html.escape(t)}</h3><ul>{items or '<li>Nothing saved yet.</li>'}</ul>" for t, items in titles.items())
    return shell("My org chart (private)", f"<h1>My org chart</h1><h2>Waiting on you</h2><pre>{html.escape(text)}</pre>{rows}")


class Handler(BaseHTTPRequestHandler):
    def send(self, code, body="", headers=()):
        data = body.encode("utf-8")
        self.send_response(code)
        for name, value in headers:
            self.send_header(name, value)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        # The Host check stops another website from reading the ideas by pointing its own name at this computer.
        if self.headers.get("Host") not in HOSTS:
            return self.send(403)
        url = urllib.parse.urlparse(self.path)
        if url.path == "/bank":
            return self.send(200, bank.render(ROOT))
        if url.path == "/chart":
            return self.send(200, render_chart())
        if url.path == "/view":
            name = urllib.parse.parse_qs(url.query).get("f", [""])[0]
            # Only a document on the list can be read, whatever the address asks for.
            found = next((p for p in private_documents() if p.exists() and p.relative_to(ROOT).as_posix() == name), None)
            if not found:
                return self.send(404)
            return self.send(200, shell(found.stem, f"<pre>{html.escape(found.read_text(encoding='utf-8'))}</pre>"))
        if url.path != "/":
            return self.send(404)
        self.send(200, render(load_ideas()))

    def do_POST(self):
        # Only this page may save: another website's form carries its own Origin.
        if self.headers.get("Host") not in HOSTS or self.headers.get("Origin") not in {f"http://{h}" for h in HOSTS}:
            return self.send(403)
        form = urllib.parse.parse_qs(self.rfile.read(int(self.headers.get("Content-Length", 0))).decode("utf-8"))
        value = lambda name: form.get(name, [""])[0]
        try:
            if self.path == "/star":
                bank.toggle_star(ROOT, value("id"))
                return self.send(200)
            decide(value("file"), value("status"), value("category"), value("note"))
        except ValueError as error:
            return self.send(400, html.escape(str(error)))
        self.send(303, headers=[("Location", "/")])

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print(f"Book ideas: http://127.0.0.1:{PORT}/")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()

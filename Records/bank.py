"""The idea bank screen, served by manage.py at /bank. Reads bank/*.jsonl; stars go to bank/shortlist.json."""
import difflib
import json
import pathlib

FACTORS = [("demand", 25, "Demand"), ("gap", 25, "Gap in the market"), ("checkable", 15, "Can be checked"),
           ("fit", 10, "Fits what we have"), ("ease", 10, "Ease of building"), ("durability", 15, "Stays useful")]
CATEGORIES = {"databases": "Databases and SQL", "testing": "Testing and quality", "agents": "AI agents",
              "networking": "Networking and web", "commandline": "Command line", "formats": "Parsers and formats",
              "security": "Security and reliability", "devops": "Build and DevOps", "dotnet": ".NET ports",
              "frontier": "Frontier"}


def load(root):
    """Every idea in the bank, and the number of lines that could not be used."""
    ideas, bad = [], 0
    for path in sorted((root / "bank").glob("*.jsonl")):
        for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
            if not line.strip():
                continue
            try:
                idea = json.loads(line)
                for key, _, _ in FACTORS:
                    idea[key] = min(5, max(1, int(idea[key])))
                idea["title"], idea["software"] = str(idea["title"]), str(idea["software"])
            except (ValueError, KeyError, TypeError):
                bad += 1
                continue
            idea["id"] = f"{path.stem}-{number}"
            idea["category"] = CATEGORIES.get(path.stem, path.stem)
            ideas.append(idea)
    return ideas, bad


def mark_look_alikes(ideas):
    """Name the earlier idea that an idea reads almost the same as, so that it is not counted as new."""
    seen = {}
    for idea in ideas:
        name = " ".join(idea["title"].lower().split())
        near = difflib.get_close_matches(name, seen, n=1, cutoff=0.86)
        idea["like"] = seen[near[0]] if near else ""
        seen.setdefault(name, idea["title"])


def stars(root):
    path = root / "bank" / "shortlist.json"
    return set(json.loads(path.read_text(encoding="utf-8"))) if path.exists() else set()


def toggle_star(root, idea_id):
    if idea_id not in {idea["id"] for idea in load(root)[0]}:
        raise ValueError("unknown idea")
    chosen = stars(root) ^ {idea_id}
    (root / "bank" / "shortlist.json").write_text(json.dumps(sorted(chosen), indent=1), encoding="utf-8")


def render(root):
    ideas, bad = load(root)
    mark_look_alikes(ideas)
    chosen = stars(root)
    for idea in ideas:
        idea["star"] = idea["id"] in chosen
    # "</" would end the script block early, and the ideas hold text read from the web.
    data = json.dumps({"ideas": ideas, "factors": FACTORS, "bad": bad}, ensure_ascii=False).replace("<", "\\u003c")
    return PAGE.replace("__DATA__", data)


PAGE = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Idea bank</title><style>
:root{color-scheme:light dark;--line:#8884;--hi:#d9702a}
body{font:15px/1.45 system-ui,sans-serif;max-width:70rem;margin:1.5rem auto;padding:0 1rem}
h1{margin:0}.muted{opacity:.65}a{color:var(--hi)}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(12rem,1fr));gap:.5rem;margin:1rem 0}
.tile{border:1px solid var(--line);border-radius:8px;padding:.5rem .7rem;cursor:pointer;text-align:left;background:none;color:inherit;font:inherit}
.tile.on{border-color:var(--hi);box-shadow:0 0 0 1px var(--hi)}.tile b{display:block}
.sliders{display:flex;flex-wrap:wrap;gap:.4rem 1.2rem}.sliders label{display:flex;gap:.4rem;align-items:center}
.sliders input{width:7rem}.bar{display:flex;flex-wrap:wrap;gap:.6rem;align-items:center;margin:1rem 0}
#q{flex:1 1 14rem;font:inherit;padding:.3rem .6rem}
.row{border-bottom:1px solid var(--line);padding:.45rem 0;display:grid;grid-template-columns:2.5rem 3.5rem 1fr 2rem;gap:.5rem}
.score{font-weight:700;font-size:1.2rem;color:var(--hi)}.head{cursor:pointer}
.more{grid-column:3/5;display:none}.row.open .more{display:block}
.factor{display:grid;grid-template-columns:11rem 8rem auto;gap:.5rem;align-items:center}
.meter{height:.5rem;background:var(--line);border-radius:4px}.meter i{display:block;height:100%;background:var(--hi);border-radius:4px}
.tag{font-size:.75rem;border:1px solid var(--line);border-radius:4px;padding:0 .3rem;margin-left:.3rem}
button{font:inherit;cursor:pointer}.star{background:none;border:0;font-size:1.2rem;color:var(--hi)}
</style>
<p><a href="/chart">My org chart</a> · <a href="/">Reviewed ideas</a></p>
<h1>Idea bank</h1><p class="muted" id="count"></p>
<details><summary><b>How the ranking is worked out</b> (move a slider to change what matters to you)</summary>
<p>Each idea is our own open-source project plus its cookbook. It was given 1 to 5 on six factors by an AI agent.
Viability is the weighted total, 0 to 100. <b>These are judgements, not market data.</b> "Checked" means the rival or the
original was looked up on the web; treat all others as unverified, licences included.</p>
<div class="sliders" id="sliders"></div></details>
<div class="tiles" id="tiles"></div>
<div class="bar"><input id="q" type="search" placeholder="Search: postgres, port, parser...">
<label><input type="checkbox" id="starred"> Starred</label><label><input type="checkbox" id="checked"> Checked</label>
<label><input type="checkbox" id="quick"> Quick to build</label><span id="shown" class="muted"></span></div>
<div id="list"></div><p><button id="next">Show 50 more</button></p>
<script>
const {ideas, factors, bad} = __DATA__;
const weights = Object.fromEntries(factors.map(([k, w]) => [k, w]));
let category = "", limit = 25;
const $ = id => document.getElementById(id);
const make = (tag, text, cls) => { const n = document.createElement(tag); if (text !== undefined) n.textContent = text; if (cls) n.className = cls; return n; };
const score = i => { const total = factors.reduce((s, [k]) => s + weights[k], 0) || 1;
  return Math.round(factors.reduce((s, [k]) => s + weights[k] * (i[k] - 1) / 4, 0) * 100 / total); };

function row(idea, rank) {
  const box = make("div", undefined, "row"), head = make("div", undefined, "head"), more = make("div", undefined, "more");
  head.append(make("b", idea.title), make("span", idea.kind, "tag"), make("span", idea.category, "tag"));
  if (idea.checked) head.append(make("span", "checked", "tag"));
  if (idea.like) head.append(make("span", "looks like another", "tag"));
  head.append(make("div", idea.software, "muted"));
  head.onclick = () => box.classList.toggle("open");
  for (const [k, , label] of factors) {
    const line = make("div", undefined, "factor"), meter = make("div", undefined, "meter"), fill = make("i");
    fill.style.width = idea[k] * 20 + "%"; meter.append(fill);
    line.append(make("span", label + " (" + weights[k] + ")"), meter, make("span", idea[k] + " of 5"));
    more.append(line);
  }
  for (const [label, value] of [["Why", idea.why], ["Main risk", idea.risk], ["Reader", idea.reader],
       ["Ports", idea.original], ["Licence", idea.licence], ["Looks like", idea.like]])
    if (value) { const p = make("p"); p.append(make("b", label + ": "), value); more.append(p); }
  if (/^https?:\\/\\//.test(idea.url || "")) { const a = make("a", idea.url); a.href = idea.url; a.rel = "noreferrer"; a.target = "_blank"; more.append(a); }
  const star = make("button", idea.star ? "\\u2605" : "\\u2606", "star");
  star.title = "Shortlist";
  star.onclick = async () => {
    const reply = await fetch("/star", {method: "POST", body: new URLSearchParams({id: idea.id})});
    if (reply.ok) { idea.star = !idea.star; draw(); }
  };
  box.append(make("span", String(rank), "muted"), make("span", String(score(idea)), "score"), head, star, more);
  return box;
}

function draw() {
  const words = $("q").value.toLowerCase().split(/\\s+/).filter(Boolean);
  const ranked = [...ideas].sort((a, b) => score(b) - score(a) || a.title.localeCompare(b.title));
  const found = ranked.filter(i => (!category || i.category === category) && (!$("starred").checked || i.star)
    && (!$("checked").checked || i.checked) && (!$("quick").checked || i.ease >= 4)
    && words.every(w => [i.title, i.software, i.kind, i.original, i.reader, i.category].join(" ").toLowerCase().includes(w)));
  $("list").replaceChildren(...found.slice(0, limit).map((i, n) => row(i, n + 1)));
  $("shown").textContent = Math.min(limit, found.length) + " of " + found.length;
  $("next").hidden = found.length <= limit;
  const names = [...new Set(ideas.map(i => i.category))];
  $("tiles").replaceChildren(...["", ...names].map(name => {
    const mine = ranked.filter(i => !name || i.category === name);
    const tile = make("button", undefined, "tile" + (name === category ? " on" : ""));
    tile.append(make("b", name || "Everything"), make("span", mine.length + " ideas, " + mine.filter(i => score(i) >= 70).length + " score 70+"),
      make("div", mine.length ? "Best: " + mine[0].title : "", "muted"));
    tile.onclick = () => { category = name; limit = 25; draw(); };
    return tile;
  }));
}

for (const [k, w, label] of factors) {
  const wrap = make("label", label), input = make("input"), shown = make("span", String(w));
  Object.assign(input, {type: "range", min: 0, max: 50, value: w});
  input.oninput = () => { weights[k] = +input.value; shown.textContent = input.value; draw(); };
  wrap.append(input, shown); $("sliders").append(wrap);
}
$("count").textContent = ideas.length + " ideas." + (bad ? " " + bad + " lines could not be read." : "");
for (const id of ["q", "starred", "checked", "quick"]) $(id).oninput = () => { limit = 25; draw(); };
$("next").onclick = () => { limit += 50; draw(); };
draw();
</script></html>"""

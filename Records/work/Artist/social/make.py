"""Draws the GitHub social preview cards (1280x640) from the books' own covers and animals.
Run: python make.py <folder holding the repositories>. Writes one self-contained SVG per repository beside
this file. Reads only; changes nothing in a book repository. Artist, Oh Really Media, 2027-01-01."""
import re, sys, pathlib

root = pathlib.Path(sys.argv[1])
out = pathlib.Path(__file__).parent
INK, SAND, MUTED, DIM = "#1C1A17", "#F3E6D0", "#6B5E4D", "#B8A98F"
FONT = "Helvetica Neue, Helvetica, Arial, sans-serif"
NOTICE = "<!-- Copyright (c) 2027 Stewart Rogers. All rights reserved. The animal is the book's own mark. Drawn by the Artist, Oh Really Media, from {src}. -->"

BOOKS = {
    "Surly": dict(animal="gila-monster", sub="The Surl and Curl Cookbook", site="surly.ohreallymedia.com",
                  tag=["Network documentation", "that proves its claims."], size=170,
                  alt="a Gila monster in black and orange with GILA MONSTER lettered across it in crayon"),
    "Snippy": dict(animal="chihuahua", sub="The Snip Cookbook", site="snippy.ohreallymedia.com",
                   tag=["Finding, searching and shaping files", "and data, from one command."], size=170,
                   alt="a black chihuahua with CHIHUAHUA lettered across it in crayon"),
    "ScOWLy": dict(animal="owl", sub="The ScOWL Cookbook", site="scowly.ohreallymedia.com",
                   tag=["Teach your database", "what its data means."], size=150,
                   alt="a scowling black owl with violet brows and OWL lettered across it in crayon"),
}
PROGRAMS = {
    "Curl": dict(book="Surly", makes=["The curl command-line client,", "rewritten in C#"],
                 note="Not affiliated with the curl project.", size=180),
    "Surl": dict(book="Surly", makes=["The server that answers Curl"],
                 note="Not affiliated with the curl project.", size=180),
    "Snip": dict(book="Snippy", makes=["Ten file and data tools", "behind one command"], note="", size=180),
    "ScOWL": dict(book="ScOWLy", makes=["Answers about your data by what", "it means, not by its tables"], note="", size=160),
}

def group(text, start):
    """The whole <g ...>...</g> that opens at start."""
    depth, i = 0, start
    for m in re.finditer(r"<g\b|</g>", text[start:]):
        depth += 1 if m.group() != "</g>" else -1
        if depth == 0:
            return text[start:start + m.end()]
    raise ValueError("unclosed group")

def load(book):
    b = BOOKS[book]
    images = root / book / "Book" / "images"
    cover = (images / "cover.svg").read_text(encoding="utf-8")
    animal = (images / (b["animal"] + ".svg")).read_text(encoding="utf-8")
    m = re.search(r'<image href="%s\.svg" x="(\d+)" y="(\d+)" width="(\d+)" height="(\d+)"/>' % b["animal"], cover)
    x, y, w, h = map(int, m.groups())
    vb = re.search(r'viewBox="([^"]+)"', animal).group(1)
    inner = re.sub(r"<!--.*?-->", "", animal[animal.index(">") + 1:animal.rindex("</svg>")], flags=re.S).strip()
    accent = re.search(r'<rect x="36" y="534" width="1128" height="6" fill="(#[0-9A-Fa-f]{6})"/>', cover).group(1)
    name = group(cover, cover.index('<g id="animal-name"'))
    crayon = re.search(r'<filter id="crayon".*?</filter>', cover, flags=re.S).group()
    return dict(b, x=x, y=y, w=w, h=h, vb=vb, inner=inner, accent=accent, name=name, crayon=crayon)

def placed(a, bx, by, bw, bh, with_name):
    """The animal as it sits on the cover, scaled to fit the box and centred in it."""
    s = min(bw / a["w"], bh / a["h"])
    tx = bx + (bw - a["w"] * s) / 2 - a["x"] * s
    ty = by + (bh - a["h"] * s) / 2 - a["y"] * s
    body = '<svg x="%d" y="%d" width="%d" height="%d" viewBox="%s">\n%s\n</svg>' % (a["x"], a["y"], a["w"], a["h"], a["vb"], a["inner"])
    return '<g transform="translate(%.1f %.1f) scale(%.4f)">\n%s\n%s\n</g>' % (tx, ty, s, body, a["name"] if with_name else "")

def head(label, a, src):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 640" width="1280" height="640" role="img" aria-label="%s">\n'
            '  %s\n  <defs>%s</defs>\n' % (label, NOTICE.format(src=src), a["crayon"]))

def imprint(fill, a):
    return ('<text x="84" y="118" font-family="%s" font-size="34" font-weight="800" fill="%s">Oh Really Media<tspan fill="%s">.</tspan></text>\n'
            % (FONT, fill, a["accent"]))

def band(a, left, right):
    return ('<rect x="0" y="560" width="1280" height="80" fill="%s"/>\n'
            '<g font-family="%s" font-weight="800" fill="%s" font-size="30">'
            '<text x="84" y="611" letter-spacing="5">%s</text>'
            '<text x="1196" y="611" text-anchor="end">%s</text></g>\n' % (a["accent"], FONT, INK, left, right))

def book_card(book):
    a = load(book)
    s = head("%s: %s, from Oh Really Media, with %s" % (book, a["sub"], a["alt"]), a,
             "%s/Book/images/cover.svg and %s.svg" % (book, a["animal"]))
    s += '<rect width="1280" height="640" fill="%s"/>\n' % SAND + imprint(INK, a)
    s += '<g font-family="%s" fill="%s">\n' % (FONT, INK)
    s += '<text x="78" y="280" font-size="%d" font-weight="800" letter-spacing="-6">%s</text>\n' % (a["size"], book)
    s += '<text x="84" y="368" font-size="42" font-weight="700">%s</text>\n' % a["sub"]
    for i, line in enumerate(a["tag"]):
        s += '<text x="84" y="%d" font-size="31" fill="%s">%s</text>\n' % (430 + 42 * i, MUTED, line)
    s += '</g>\n' + placed(a, 680, 70, 540, 450, True) + "\n"
    s += band(a, "COOKBOOK", a["site"]) + "</svg>\n"
    (out / ("%s.svg" % book.lower())).write_text(s, encoding="utf-8", newline="\n")

def program_card(name):
    p = PROGRAMS[name]
    a = load(p["book"])
    s = head("%s: %s. Its cookbook is %s, from Oh Really Media. With the book's animal, %s" % (
        name, " ".join(p["makes"]).rstrip("."), p["book"], a["alt"].split(" with ")[0] if " lettered" in a["alt"] else a["alt"]), a,
        "%s/Book/images/%s.svg" % (p["book"], a["animal"]))
    s += '<rect width="1280" height="640" fill="%s"/>\n' % INK + imprint(SAND, a)
    s += '<g font-family="%s" fill="%s">\n' % (FONT, SAND)
    s += '<text x="78" y="300" font-size="%d" font-weight="800" letter-spacing="-6">%s</text>\n' % (p["size"], name)
    y = 386
    for line in p["makes"]:
        s += '<text x="84" y="%d" font-size="38" font-weight="700">%s</text>\n' % (y, line)
        y += 48
    if p["note"]:
        s += '<text x="84" y="%d" font-size="25" fill="%s">%s</text>\n' % (y + 4, DIM, p["note"])
    s += '</g>\n<rect x="724" y="76" width="472" height="420" rx="8" fill="%s"/>\n' % SAND
    s += '<rect x="724" y="488" width="472" height="8" fill="%s"/>\n' % a["accent"]
    s += placed(a, 744, 96, 432, 372, False) + "\n"
    s += band(a, "PROGRAM", "Recipes: %s, %s" % (p["book"], a["sub"])) + "</svg>\n"
    (out / ("%s.svg" % name.lower())).write_text(s, encoding="utf-8", newline="\n")

for b in BOOKS: book_card(b)
for p in PROGRAMS: program_card(p)

"""Builds the static site from catalog.json.  Run:  python build.py
Writes index.html, catalog.html, about.html, agents.html, org-chart.html, books/<slug>.html, factory/index.html, messages/index.html, 404.html,
llms.txt, sitemap.xml, robots.txt, site.webmanifest and (when a key is set) the IndexNow key file.
To add a book: add an entry to catalog.json, then run this script.

SEO is driven by catalog.json, so nothing here needs editing for routine changes:
  publisher.seo   site-wide settings: language, icons, share image, verification codes, robots rules
  pages.<file>    title / description / image / noindex / schema overrides for one page
  books[].seo     the same overrides for a book page, plus keywords, isbn and date_published
See README.md for every key. The build prints SEO warnings; it never fails on them."""
import hashlib
import json
import re
import struct
import sys
from datetime import date
from html import escape as e
from itertools import groupby
from pathlib import Path
from urllib.parse import urlparse
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).parent / "site"
DATA = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
PUB, BOOKS = DATA["publisher"], DATA["books"]
FACTORIES = DATA["factories"]  # the dark factories on the tour; "pages" is where each publishes its film, board and coverage
FACTORIES_WITH_LANES = [f for f in FACTORIES if f.get("has_lanes", True)]  # these also publish status.json, what is being worked on now
ORGANIZATION = DATA.get("organization")  # who is a person and who is an AI agent: the org chart page and llms.txt
# The repositories that exchange messages, each with its parent: the message board and the factory tour's mail room read them
MESSAGE_REPOSITORIES = list(json.loads((ROOT / "messages" / "repositories.json").read_text(encoding="utf-8")))
MACHINE_READABLE_KINDS = DATA.get("machine_readable_kinds", {})  # a label and one sentence for each key of books[].machine_readable
BOOK_TYPES = DATA.get("book_types")  # the types of book, and what is being started: the About page and llms.txt
# A type with a "key" is a category: a tab and a shelf on the home page and a section of the catalog. A book names its
# category with "type"; without one it is in the first.
CATEGORIES = [kind for kind in (BOOK_TYPES or {}).get("types", []) if kind.get("key")]
for b in BOOKS:
    if CATEGORIES and b.get("type", CATEGORIES[0]["key"]) not in [kind["key"] for kind in CATEGORIES]:
        sys.exit(f"{b['slug']}: unknown type {b['type']!r}; catalog.json defines: {', '.join(kind['key'] for kind in CATEGORIES)}")
STAGES = DATA.get("stages", {})  # a book picks one with "stage"; one with a "banner" is unfinished, and says so
for b in BOOKS:
    if b.get("stage") and b["stage"] not in STAGES:  # a typo must not publish the book without its warning
        sys.exit(f"{b['slug']}: unknown stage {b['stage']!r}; catalog.json defines: {', '.join(STAGES) or 'none'}")
SEO = PUB.get("seo", {})
PAGE_OVERRIDES = DATA.get("pages", {})
BASE_URL = PUB["site_url"].rstrip("/") + "/"
ROOT_PATH = urlparse(BASE_URL).path  # "/" when the site is served at the domain root
LANGUAGE = SEO.get("language", "en")
ORGANIZATION_ID = BASE_URL + "#organization"
WEBSITE_ID = BASE_URL + "#website"
TODAY = date.today().isoformat()

EDITOR = PUB.get("editor", {})  # {"name": ..., "url": ...}: the editor's public profile
FOOTER = ("Copyright (c) 2027 Stewart Rogers. Book text is under "
          '<a href="https://creativecommons.org/licenses/by-nd/4.0/">Creative Commons Attribution-NoDerivatives 4.0</a>; '
          'example code under the <a href="https://www.apache.org/licenses/LICENSE-2.0">Apache License 2.0</a>. '
          "Published by " + e(PUB["name"]) + "."
          + (f' Contact: <a href="mailto:{e(PUB["email"])}">{e(PUB["email"])}</a>' if PUB.get("email") else "")
          + (f' · Editor: <a href="{e(EDITOR["url"])}" rel="author">{e(EDITOR["name"])} on LinkedIn</a>' if EDITOR.get("url") else "")
          + ("." if PUB.get("email") or EDITOR.get("url") else ""))

# The home page's easter egg (Stewart, 2027-01-01): a tiny Piggy in the bottom corner of the Toolsmith's Handbooks
# tab, whose covers are Piggies. It is in that tab's panel, so it shows, and takes the Tab key, only while that tab
# is open. A plain link to a video.
# Nothing is loaded from the video's site until the reader follows the link. The drawing is the Artist's
# piggy-egg.svg (Copyright (c) 2027 Stewart Rogers), inline so that it takes the colour of the text around it.
EGG_URL = "https://www.youtube.com/watch?v=vPZ7Ow742qI"
EGG_TAB = "handbooks"  # the key of the category whose tab holds it
EGG_LABEL = "Piggy: opens a YouTube video in a new tab"
EGG = (f'<a class="egg" href="{EGG_URL}" target="_blank" rel="noopener nofollow" aria-label="{EGG_LABEL}" title="{EGG_LABEL}">'
       '<svg viewBox="0 0 32 32" width="18" height="18" fill="currentColor" aria-hidden="true" focusable="false">'
       '<path d="M3 3C8 2.5 12.5 4.5 14 8.5L7 13C4 10.500 2.600 7 3 3Z"/>'
       '<path d="M29 3C24 2.5 19.5 4.5 18 8.5L25 13C28 10.500 29.400 7 29 3Z"/>'
       '<path fill-rule="evenodd" d="M16 6C23.5 6 29 11 29 17.5C29 24.5 23.5 29.5 16 29.5C8.500 29.5 3 24.5 3 17.5C3 11 8.500 6 16 6Z'
       'M10.600 12.200a2 2.200 0 1 0 .01 0ZM21.400 12.200a2 2.200 0 1 0 .01 0Z'
       'M16 16.400C20.200 16.400 23 18.400 23 21.200C23 24 20.200 26 16 26C11.800 26 9 24 9 21.200C9 18.400 11.800 16.400 16 16.400Z"/>'
       '<ellipse cx="13.300" cy="21.200" rx="1.500" ry="2.100"/><ellipse cx="18.700" cy="21.200" rx="1.500" ry="2.100"/>'
       '</svg></a>')

VERIFICATION_META_NAMES = {
    "google": "google-site-verification",
    "bing": "msvalidate.01",
    "yandex": "yandex-verification",
    "baidu": "baidu-site-verification",
    "naver": "naver-site-verification",
    "pinterest": "p:domain_verify",
    "facebook": "facebook-domain-verification",
}

warnings = []
eggs_built = {}  # page path, with #tab for one in a tab -> the address its easter egg opens; checked against EasterEggs.md when the build ends
sitemap_entries = []  # (absolute url, lastmod)
indexed_titles, indexed_descriptions = [], []


def asset(site_path, href=None):
    """The link to a stylesheet or script, with ?v= and a short hash of the file. A changed file gets a new address, so
    a browser never uses the copy it kept of the old file with a new page. href is the link as the page writes it, when
    the page is not at the top of the site. Line endings are left out of the hash: it is the same on every computer."""
    content = (ROOT / site_path).read_bytes().replace(b"\r\n", b"\n")
    return f"{href or site_path}?v={hashlib.sha256(content).hexdigest()[:10]}"


def absolute_url(site_path):
    """Absolute URL for a path inside site/. index.html files map to their folder."""
    if re.match(r"https?://", site_path):
        return site_path
    if site_path == "index.html":
        return BASE_URL
    if site_path.endswith("/index.html"):
        site_path = site_path[: -len("index.html")]
    return BASE_URL + site_path


def image_size(site_path):
    """(width, height) of a PNG, JPEG, GIF or SVG under site/, or None."""
    file = ROOT / site_path
    if not file.exists():
        warnings.append(f"missing image: {site_path}")
        return None
    data = file.read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", data[16:24])
    if data[:6] in (b"GIF87a", b"GIF89a"):
        return struct.unpack("<HH", data[6:10])
    if data[:2] == b"\xff\xd8":
        offset = 2
        while offset < len(data) - 9:
            marker, length = data[offset + 1], struct.unpack(">H", data[offset + 2:offset + 4])[0]
            if marker in (0xC0, 0xC1, 0xC2):
                height, width = struct.unpack(">HH", data[offset + 5:offset + 9])
                return width, height
            offset += 2 + length
    if file.suffix == ".svg":
        svg_tag = re.search(r"<svg\b[^>]*>", data.decode("utf-8", "ignore"))
        if svg_tag:
            width = re.search(r'\bwidth="(\d+)', svg_tag[0])
            height = re.search(r'\bheight="(\d+)', svg_tag[0])
            if width and height:
                return int(width[1]), int(height[1])
    return None


def image_mime_type(site_path):
    return {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif",
            ".webp": "image/webp", ".svg": "image/svg+xml"}.get(Path(site_path).suffix.lower(), "")


def img_tag(site_path, alt, up, lazy=False):
    size = image_size(site_path)
    dimensions = f' width="{size[0]}" height="{size[1]}"' if size else ""
    loading = ' loading="lazy" decoding="async"' if lazy else ""
    if not alt:
        warnings.append(f"image without alt text: {site_path}")
    return f'<img src="{up}{e(site_path)}" alt="{e(alt)}"{dimensions}{loading}>'


def linked(text):
    """Escaped text in which [label](https://address) becomes a link."""
    return re.sub(r"\[([^\]]+)\]\((https://[^)\s]+)\)", r'<a href="\2">\1</a>', e(text))


def stage_of(book):
    """The book's stage ({"label", "short", "banner"}), which its ribbon shows, or None."""
    return STAGES[book["stage"]] if book.get("stage") else None


def unpublished(book):
    """True for a book of which nothing is published yet: its stage says so with "unpublished"."""
    return bool(stage_of(book) and stage_of(book).get("unpublished"))


def warning_of(book):
    """The stage of an unfinished book, or None. A stage without a "banner", such as released, warns of nothing."""
    stage = stage_of(book)
    return stage if stage and stage.get("banner") else None


def full_title(book):
    """Title and subtitle, marked with the stage: "Snippy: The Snip Cookbook (alpha)"."""
    stage = warning_of(book)
    return f"{book['title']}: {book['subtitle']}" + (f" ({stage['label'].lower()})" if stage else "")


def staged_text(book, text):
    """Text that is read away from the page (search results, llms.txt), led by the stage."""
    stage = warning_of(book)
    return f"{stage['label']}, {stage['short'].lower()}: {text}" if stage else text


def stage_banner(book):
    stage = warning_of(book)
    if not stage:
        return ""
    return (f'<aside class="stage-banner" aria-label="{e(stage["label"])} notice"><div class="wrap">'
            f'<strong>{e(stage["label"])}: {e(stage["short"].lower())}.</strong> {e(stage["banner"])}</div></aside>\n')


def cover_html(book, up, lazy=False):
    """A book's cover, with a ribbon across it while the book is in a stage."""
    cover, stage = plain_cover_html(book, up, lazy), stage_of(book)
    if not stage:
        return cover
    return f'<span class="staged-cover">{cover}<span class="ribbon{" long" if len(stage["label"]) > 8 else ""}">{e(stage["label"])}</span></span>'


def plain_cover_html(book, up, lazy):
    """A book's cover. With live_cover set, the book's own site supplies a film and a picture with a window
    for it, laid over the saved still; the still shows when that site is down or the reader wants less motion."""
    still = img_tag(book["cover"], book["cover_alt"], up, lazy)
    live = book.get("live_cover")
    if not live:
        return still
    left, top, width, height = live["film_panel_percent"]
    return (f'<span class="live-cover">{still}'
            f'<video autoplay muted loop playsinline aria-hidden="true" tabindex="-1" '
            f'style="left:{left}%;top:{top}%;width:{width}%;height:{height}%">'
            f'<source src="{e(live["film"])}" type="video/mp4" media="(prefers-reduced-motion: no-preference)"></video>'
            f'<img class="window" src="{e(live["picture"])}" alt="" '
            f'onerror="this.parentNode.classList.add(\'offline\')"></span>')


def first_non_empty(*values):
    return next((value for value in values if value), "")


def organization_schema():
    organization = {"@type": "Organization", "@id": ORGANIZATION_ID, "name": PUB["name"], "url": BASE_URL,
                    "description": PUB["description"]}
    if PUB.get("email"):
        organization["email"] = PUB["email"]
        organization["contactPoint"] = {"@type": "ContactPoint", "contactType": "editorial", "email": PUB["email"]}
        if EDITOR.get("name"):
            organization["contactPoint"]["name"] = EDITOR["name"]
        if EDITOR.get("url"):
            organization["contactPoint"]["url"] = EDITOR["url"]
    logo = SEO.get("logo")
    if logo:
        organization["logo"] = {"@type": "ImageObject", "url": absolute_url(logo)}
        size = image_size(logo)
        if size:
            organization["logo"].update(width=size[0], height=size[1])
    same_as = SEO.get("same_as") or [PUB.get("github")]
    organization["sameAs"] = [url for url in same_as if url]
    topics = dict.fromkeys(keyword for b in BOOKS for keyword in b.get("seo", {}).get("keywords", []))
    organization["knowsAbout"] = [*topics, "AI agents", "dark factory"]
    return organization


def website_schema():
    return {"@type": "WebSite", "@id": WEBSITE_ID, "url": BASE_URL, "name": PUB["name"],
            "description": PUB["description"], "publisher": {"@id": ORGANIZATION_ID}, "inLanguage": LANGUAGE}


def breadcrumb_schema(page_url, crumbs):
    items = [{"@type": "ListItem", "position": position, "name": name, "item": absolute_url(path)}
             for position, (name, path) in enumerate([("Home", "index.html")] + list(crumbs), start=1)]
    return {"@type": "BreadcrumbList", "@id": page_url + "#breadcrumb", "itemListElement": items}


def book_list_schema():
    return {"@type": "ItemList", "itemListOrder": "https://schema.org/ItemListUnordered",
            "numberOfItems": len(BOOKS),
            "itemListElement": [{"@type": "ListItem", "position": position, "name": full_title(b),
                                 "url": absolute_url(f"books/{b['slug']}.html")}
                                for position, b in enumerate(BOOKS, start=1)]}


def person_schema(name):
    """A Person, with profile links from publisher.seo.people.<name>.same_as when present."""
    person = {"@type": "Person", "name": name}
    profile = SEO.get("people", {}).get(name, {})
    if profile.get("url"):
        person["url"] = profile["url"]
    if profile.get("same_as"):
        person["sameAs"] = profile["same_as"]
    return person


def book_schema(b, page_url):
    book_seo = b.get("seo", {})
    book = {"@type": "Book", "@id": page_url + "#book", "name": b["title"], "alternativeHeadline": b["subtitle"],
            "headline": f"{b['title']}: {b['subtitle']}", "description": b["description"], "abstract": staged_text(b, b["summary"]),
            "url": page_url, "image": absolute_url(b["cover"]), "inLanguage": LANGUAGE,
            "author": person_schema(b["author"]), "publisher": {"@id": ORGANIZATION_ID},
            "creativeWorkStatus": b.get("status", ""), "license": b.get("license_url", ""),
            "sameAs": [link["url"] for link in b.get("links", [])] + book_seo.get("same_as", []),
            "keywords": ", ".join(book_seo.get("keywords", [])),
            "isbn": book_seo.get("isbn", ""), "datePublished": book_seo.get("date_published", "")}
    book.update(book_seo.get("schema", {}))
    return {key: value for key, value in book.items() if value not in ("", [], None)}


def json_ld(graph):
    text = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    return '<script type="application/ld+json">\n' + text.replace("</", "<\\/") + "\n</script>"


def head_tags(*, title, description, page_url, up, image, image_alt, og_type, noindex, extra_og=()):
    image_url = absolute_url(image) if image else ""
    image_size_found = image_size(image) if image and not re.match(r"https?://", image) else None
    robots = "noindex, follow" if noindex else SEO.get("robots", "index, follow")
    tags = [
        f"<title>{e(title)}</title>",
        f'<meta name="description" content="{e(description)}">',
        f'<meta name="robots" content="{e(robots)}">',
    ]
    if not noindex:
        tags.append(f'<link rel="canonical" href="{e(page_url)}">')
    tags += [f'<meta name="{name}" content="{e(SEO["verification"][key])}">'
             for key, name in VERIFICATION_META_NAMES.items() if SEO.get("verification", {}).get(key)]
    tags += [
        f'<meta name="author" content="{e(PUB["name"])}">',
        '<meta name="color-scheme" content="light dark">',
        f'<meta name="theme-color" content="{e(SEO.get("theme_color", "#000000"))}">',
        f'<meta property="og:site_name" content="{e(PUB["name"])}">',
        f'<meta property="og:type" content="{e(og_type)}">',
        f'<meta property="og:title" content="{e(title)}">',
        f'<meta property="og:description" content="{e(description)}">',
        f'<meta property="og:url" content="{e(page_url)}">',
        f'<meta property="og:locale" content="{e(SEO.get("locale", "en_US"))}">',
    ]
    if image_url:
        tags.append(f'<meta property="og:image" content="{e(image_url)}">')
        if image_mime_type(image):
            tags.append(f'<meta property="og:image:type" content="{image_mime_type(image)}">')
        if image_size_found:
            tags.append(f'<meta property="og:image:width" content="{image_size_found[0]}">')
            tags.append(f'<meta property="og:image:height" content="{image_size_found[1]}">')
        tags.append(f'<meta property="og:image:alt" content="{e(image_alt)}">')
    tags += [f'<meta property="{e(prop)}" content="{e(value)}">' for prop, value in extra_og if value]
    tags.append(f'<meta name="twitter:card" content="{"summary_large_image" if image_url else "summary"}">')
    if SEO.get("twitter_site"):
        tags.append(f'<meta name="twitter:site" content="{e(SEO["twitter_site"])}">')
    tags += [f'<meta name="twitter:title" content="{e(title)}">',
             f'<meta name="twitter:description" content="{e(description)}">']
    if image_url:
        tags += [f'<meta name="twitter:image" content="{e(image_url)}">',
                 f'<meta name="twitter:image:alt" content="{e(image_alt)}">']
    if SEO.get("favicon"):
        tags.append(f'<link rel="icon" href="{up}{e(SEO["favicon"])}" type="{image_mime_type(SEO["favicon"])}">')
    if SEO.get("apple_touch_icon"):
        tags.append(f'<link rel="apple-touch-icon" href="{up}{e(SEO["apple_touch_icon"])}">')
    tags += [f'<link rel="manifest" href="{up}site.webmanifest">',
             f'<link rel="alternate" type="text/plain" href="{up}llms.txt" title="llms.txt">',
             f'<link rel="alternate" type="application/json" href="{up}catalog.json" title="Catalog data">',
             f'<link rel="sitemap" type="application/xml" href="{up}sitemap.xml">']
    return "\n".join(tags)


def check_lengths(path, title, description):
    if not 10 <= len(title) <= 60:
        warnings.append(f"{path}: title is {len(title)} characters (aim for 10-60): {title}")
    if not 50 <= len(description) <= 160:
        warnings.append(f"{path}: description is {len(description)} characters (aim for 50-160)")


def previous_lastmods():
    sitemap = ROOT / "sitemap.xml"
    if not sitemap.exists():
        return {}
    text = sitemap.read_text(encoding="utf-8")
    return dict(re.findall(r"<loc>(.*?)</loc>\s*<lastmod>(.*?)</lastmod>", text))


PREVIOUS_LASTMODS = previous_lastmods()


def page(path, title, body, description, current="", *, overrides=None, og_type="website", page_type="WebPage",
         crumbs=(), main_entity=None, extra_og=(), in_sitemap=True, root_relative=False, banner="",
         footer_extra=""):
    """Writes one page. overrides comes from catalog.json (pages.<path> or a book's seo block)."""
    overrides = {**PAGE_OVERRIDES.get(path, {}), **(overrides or {})}
    title = first_non_empty(overrides.get("title"), title)
    description = first_non_empty(overrides.get("description"), description)
    image = first_non_empty(overrides.get("image"), SEO.get("default_image"))
    image_alt = first_non_empty(overrides.get("image_alt"), SEO.get("default_image_alt"), title)
    noindex = bool(overrides.get("noindex")) or path in SEO.get("noindex", [])
    page_url = absolute_url(path)

    up = ROOT_PATH if root_relative else "../" * path.count("/")
    home = up or "./"
    nav = [("catalog.html", "Catalog"), *([("ideas.html", "Book ideas")] if DATA.get("cookbook_ideas") else []),
           ("factory/index.html", "Factory tour"), ("agents.html", "For AI agents"),
           *([("org-chart.html", "Org chart")] if ORGANIZATION else []), ("recovery.html", "Recovery"),
           ("about.html", "About")]
    links = "".join(
        f'<a href="{up}{href.removesuffix('index.html')}"{" aria-current=page" if href == current else ""}>{text}</a>' for href, text in nav)

    web_page = {"@type": page_type, "@id": page_url + "#webpage", "url": page_url, "name": title,
                "description": description, "isPartOf": {"@id": WEBSITE_ID}, "inLanguage": LANGUAGE,
                "publisher": {"@id": ORGANIZATION_ID}}
    graph = [organization_schema(), website_schema(), web_page]
    if image:
        web_page["primaryImageOfPage"] = {"@type": "ImageObject", "url": absolute_url(image)}
    if crumbs:
        graph.append(breadcrumb_schema(page_url, crumbs))
        web_page["breadcrumb"] = {"@id": page_url + "#breadcrumb"}
    if main_entity and "@id" in main_entity:
        if len(main_entity) > 1:  # a full entity: add it to the graph and point at it
            graph.append(main_entity)
        web_page["mainEntity"] = {"@id": main_entity["@id"]}
    elif main_entity:
        web_page["mainEntity"] = main_entity
    web_page.update(overrides.get("schema", {}))

    head = head_tags(title=title, description=description, page_url=page_url, up=up, image=image,
                     image_alt=image_alt, og_type=og_type, noindex=noindex, extra_og=extra_og)
    html = f"""<!DOCTYPE html>
<html lang="{e(LANGUAGE)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head}
<link rel="stylesheet" href="{up}{asset("theme.css")}">
<link rel="stylesheet" href="{up}{asset("site.css")}">
{json_ld(graph)}
</head>
<body>
<nav class="bar"><div class="wrap"><a class="brand" href="{home}">{e(PUB['name'])}</a>{links}</div></nav>
{banner}<main class="wrap">
{body}
</main>
<footer><div class="wrap">{FOOTER}{footer_extra}</div></footer>
</body>
</html>
"""
    out = ROOT / path
    unchanged = out.exists() and out.read_text(encoding="utf-8") == html
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    for egg in re.finditer(r'<a class="egg" href="([^"]*)"', html):  # an egg in a tab's panel is at page#tab
        before = html[:egg.start()]
        tabs_before = [] if "<footer>" in before else re.findall(r'<div class="panel" id="panel-([\w-]+)">', before)
        eggs_built[path + (f"#{tabs_before[-1]}" if tabs_before else "")] = egg.group(1)

    if in_sitemap and not noindex:
        check_lengths(path, title, description)
        indexed_titles.append(title)
        indexed_descriptions.append(description)
        lastmod = PREVIOUS_LASTMODS.get(page_url, TODAY) if unchanged else TODAY
        sitemap_entries.append((page_url, lastmod))


def card(b, up="", with_summary=False):
    """A book as a card: cover, stage, title and tagline. The catalog adds the summary, which says what is in the book."""
    stage = stage_of(b)
    stage_tag = f'<span class="tag">{e(stage["short"])}</span>' if stage else ""
    summary = f'<p>{e(b["summary"])}</p>' if with_summary else ""
    return (f'<a class="book" href="{up}books/{e(b["slug"])}.html">'
            + cover_html(b, up, lazy=True)
            + f'<div class="info">{stage_tag}<h3>{e(b["title"])}: {e(b["subtitle"])}</h3>'
            f'<p>{e(b["tagline"])}</p>{summary}</div></a>')


def books_of(kind):
    """The books of one category, in the order of catalog.json."""
    return [b for b in BOOKS if b.get("type", CATEGORIES[0]["key"]) == kind["key"]]


def book_type_of(b):
    """The name of the book's type, such as "Cookbook", or None when catalog.json has no categories."""
    return next((kind["name"] for kind in CATEGORIES if b in books_of(kind)), None)


NUMBER_WORDS = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen")


def number_word(count):
    """A small count as a word, a larger one in digits."""
    return NUMBER_WORDS[count] if count < len(NUMBER_WORDS) else str(count)


FACTORY_COUNT = f"{number_word(len(FACTORIES)).capitalize()} dark {'factory' if len(FACTORIES) == 1 else 'factories'}"
FACTORY_DATA = (f'data-factories="{e(" ".join(f["name"] for f in FACTORIES))}" '
                f'data-boards="{e(" ".join(f["name"] for f in FACTORIES_WITH_LANES))}"')
# The way in to the factory tour from other pages; factory.js adds how many tasks are being worked on.
FACTORY_INVITATION = f"""<a class="factory-invitation" href="factory/">
<span class="invitation-text"><strong>AI agents build our software. You can watch.</strong>
<span id="invitation-live">{FACTORY_COUNT}, open to visitors.</span></span>
<span class="invitation-go">Take the factory tour</span></a>
<script src="{asset("factory/factory.js")}" {FACTORY_DATA} defer></script>"""


def sample_recipe_html(b, anchor=None, noun="recipe"):
    """One recipe of a book (books[].sample_recipe), copied from the book's own site: what it says beside what was printed.
    The home page shows one twice, in two tabs, so the second gets its own anchor."""
    recipe = b["sample_recipe"]
    server = f'<h3>The server</h3>\n<pre><code>{e(recipe["server"])}</code></pre>\n' if recipe.get("server") else ""
    status = f'<p class="notice">Status in {e(b["title"])}: {e(recipe["verified"])}</p>\n' if recipe.get("verified") else ""
    return f"""<section class="sample-recipe" id="{e(anchor or 'recipe-' + b['slug'])}">
<h2>A {e(noun)} from {e(b['title'])}: {e(recipe['title'])}</h2>
<p>What the book says, beside what the program printed when it ran.</p>
<div class="card">
{server}<h3>The command</h3>
<pre class="command"><code>{e(recipe['command'])}</code></pre>
<div class="cols">
<div><h3>The book says</h3>
<p>{e(recipe['claim'])}</p></div>
<div><h3>What it printed</h3>
<pre><code>{e(recipe['result'])}</code></pre></div>
</div>
{status}<p class="cta"><a href="{e(recipe['url'])}">Read the whole {e(noun)} in {e(b['title'])}</a></p>
</div>
</section>"""


def shelf_book(b):
    """One book on a shelf: its cover, its title, its tagline and its stage, linking to its page."""
    stage = stage_of(b)
    stage_tag = f'<span class="tag">{e(stage["label"])}: {e(stage["short"].lower())}</span>' if stage else ""
    return (f'<li data-title="{e(b["title"])}"><a href="books/{e(b["slug"])}.html">' + cover_html(b, "")
            + f'<span class="caption"><strong>{e(b["title"])}: {e(b["subtitle"])}</strong><span class="tagline">{e(b["tagline"])}</span>{stage_tag}</span></a></li>')


def shelf_placeholder(placeholder):
    """What stands on the shelf of a category without a book: a title, what it will be (subtitle, optional) and a
    word on where it is. It is no book yet, so it has no link and no stage. With a cover (and its cover_alt) it shows
    that picture, with the words under it; without one, a plain cover with the words on it, where a title with a full
    stop in it may break there."""
    if placeholder.get("cover"):
        name = placeholder["title"] + (f': {placeholder["subtitle"]}' if placeholder.get("subtitle") else "")
        return (f'<li data-title="{e(placeholder["title"])}"><span class="upcoming-cover">'
                + img_tag(placeholder["cover"], placeholder.get("cover_alt"), "")
                + f'</span><span class="caption"><strong>{e(name)}</strong><span class="tag">{e(placeholder["status"])}</span></span></li>')
    subtitle = f'<span>{e(placeholder["subtitle"])}</span>' if placeholder.get("subtitle") else ""
    return (f'<li data-title="{e(placeholder["title"])}"><span class="placeholder-cover">'
            f'<strong>{e(placeholder["title"]).replace(".", ".<wbr>")}</strong>{subtitle}'
            f'<span class="status">{e(placeholder["status"])}</span></span></li>')


def shelf(label, books, placeholders=(), turns=False):
    """A shelf of books. Without JavaScript it is a row of covers that scrolls sideways. shelf.js turns it into a
    carousel, one cover in front and its neighbours behind it, and shows the buttons and dots, which do nothing
    without it. With turns the books also take turns in front, and shelf.js adds a Pause button. Every shelf on a
    page works by itself. Without a book, the shelf shows the category's placeholders; without those, there is no shelf."""
    covers = "".join(shelf_book(b) for b in books) or "".join(shelf_placeholder(p) for p in placeholders)
    if not covers:
        return ""
    return f"""<section class="carousel" aria-roledescription="carousel" aria-label="{e(label)}"{" data-turns" if turns else ""}>
<ul class="shelf-books">{covers}</ul>
<div class="carousel-controls" hidden>
<button type="button" class="previous" aria-label="Previous book">&lsaquo;</button>
<span class="dots"></span>
<button type="button" class="next" aria-label="Next book">&rsaquo;</button>
</div>
<p class="visually-hidden" aria-live="polite"></p>
</section>"""


HOME = PAGE_OVERRIDES.get("index.html", {})  # "headline" and "lede" are the words at the top of the home page
first_sample = next((b for b in BOOKS if b.get("sample_recipe")), None)


def home_shelf(kind, turns):
    """A category on the Home tab: its name, its line and the way to its tab, beside its shelf."""
    return f"""<section class="shelf">
<div class="shelf-text">
<h2>{e(kind['plural'])}</h2>
<p class="lede">{e(kind['line'])}</p>
<p class="cta"><a class="alt" href="catalog.html#{e(kind['key'])}" data-tab="{e(kind['key'])}">More about {e(kind['plural'])}</a></p>
</div>
{shelf(kind['plural'], books_of(kind), kind.get('placeholders', ()), turns)}
</section>"""


def whats_new():
    """What is new, from the dates catalog.json has: when a book was published, and when the short list of ideas was
    kept. Newest first. Nothing is typed for this list, and with no dates there is no list."""
    news = []
    for b in BOOKS:
        published = b.get("seo", {}).get("date_published")
        if published:
            news.append((published, f'<a href="books/{e(b["slug"])}.html">{e(b["title"])}: {e(b["subtitle"])}</a> was '
                                    f'{"released" if b.get("stage") == "released" else "published"}.'))
    shortlist = DATA.get("cookbook_shortlist")
    if shortlist and DATA.get("cookbook_ideas") and (ROOT / "ideas.json").exists():
        count = len(shortlist["ideas"])
        news.append((shortlist["date"], f'{number_word(count).capitalize()} cookbook idea{"" if count == 1 else "s"} went on the '
                                        '<a href="ideas.html#short-list">short list</a>.'))
    if not news:
        return ""
    items = "".join(f'<li><time datetime="{e(day)}">{e(day)}</time> {text}</li>' for day, text in sorted(news, reverse=True)[:5])
    return f'<section id="new">\n<h2>What’s new</h2>\n<ul class="news">{items}</ul>\n</section>'


def being_started(kind):
    """True when book_types.upcoming is about this category: it has placeholders or books, and none is published yet."""
    books = books_of(kind)
    return bool(BOOK_TYPES.get("upcoming") and (all(unpublished(b) for b in books) if books else kind.get("placeholders")))


def category_tab(kind):
    """The tab of one category: its headline, what it is, its shelf and a sample from each of its books that has one."""
    books = books_of(kind)
    noun = kind.get("sample", "recipe")
    samples = [b for b in books if b.get("sample_recipe")]
    sample_link = f'<a class="alt" href="#recipe-{e(samples[0]["slug"])}">Read a sample {e(noun)}</a>' if samples else ""
    upcoming = f'<p class="notice">{e(BOOK_TYPES["upcoming"])}</p>' if being_started(kind) else ""
    return f"""<section class="shelf">
<div class="shelf-text">
<h1>{e(kind['headline'])}</h1>
<p class="lede">{e(kind['lede'])}</p>
{upcoming}<p class="cta"><a href="catalog.html#{e(kind['key'])}">Browse the catalog</a>{sample_link}<a class="alt" href="agents.html">For AI agents</a></p>
</div>
{shelf(kind['plural'], books, kind.get('placeholders', ()), turns=True)}
</section>
{chr(10).join(sample_recipe_html(b, noun=noun) for b in samples)}{EGG if kind['key'] == EGG_TAB else ""}"""


# Home. The tabs are radio buttons, so they work without JavaScript. The first tab is the company; then one tab for
# each category of book_types, so a new category brings its own tab and shelf. To add another tab, add (id, label,
# HTML) here. The first is the one that opens. shelf.js gives each tab its address, #<id>, and keeps to it on a
# reload and with the Back button; autocomplete="off" stops a reload from restoring another tab by itself.
# On the Home tab only the top shelf takes turns.
HOME_TABS = [("home", "Home", f"""<section class="hero">
<h1>{e(HOME.get('headline') or PUB['tagline'])}</h1>
<p class="lede">{e(HOME.get('lede') or PUB['description'])}</p>
</section>
{chr(10).join(home_shelf(kind, turns=position == 0) for position, kind in enumerate(CATEGORIES))
 or '<section class="shelf">' + shelf("Our books", BOOKS, turns=True) + "</section>"}
{sample_recipe_html(first_sample, "sample") if first_sample else ""}
<section id="made">
<h2>How it is made</h2>
<p>One person publishes {e(PUB['name'])}. AI agents build the software and the books: they write the work, test it and hand it on.</p>
{FACTORY_INVITATION}
{'<p class="cta"><a class="alt" href="org-chart.html">See the org chart</a></p>' if ORGANIZATION else ""}
</section>
<section id="agents">
<h2>For AI agents</h2>
<p>Start from <code>llms.txt</code> or <code>catalog.json</code>. Both list every title and where its machine-readable files live.</p>
<p class="cta"><a class="alt" href="agents.html">For AI agents</a></p>
</section>
{whats_new()}"""), *((kind["key"], kind["plural"], category_tab(kind)) for kind in CATEGORIES)]
tabs = "\n".join(
    f'<input type="radio" name="home-tab" id="tab-{key}"{" checked" if key == HOME_TABS[0][0] else ""} autocomplete="off">'
    f'<label for="tab-{key}">{e(label)}</label>\n<div class="panel" id="panel-{key}">\n{body}\n</div>'
    for key, label, body in HOME_TABS)
page("index.html", PUB["name"] + ": " + PUB["tagline"], f"""
<div class="tabs">
{tabs}
</div>
<script src="{asset("shelf.js")}"></script>
""", PUB["description"], main_entity=book_list_schema())

# Catalog: a section for each category, with its line. A category without a book says what is being started.
def catalog_section(kind):
    books = books_of(kind)
    below = f'<p>{e(BOOK_TYPES["upcoming"])}</p>' if being_started(kind) else ""
    if books:
        below += '<div class="grid">' + "".join(card(b, with_summary=True) for b in books) + "</div>"
    elif not below:
        below = "<p>None is published yet.</p>"
    return f'<section id="{e(kind["key"])}">\n<h2>{e(kind["plural"])}</h2>\n<p>{e(kind["line"])}</p>\n{below}\n</section>'


catalog_body = ("\n".join(catalog_section(kind) for kind in CATEGORIES)
                or '<div class="grid">' + "".join(card(b, with_summary=True) for b in BOOKS) + "</div>")
page("catalog.html", "Catalog | " + PUB["name"], f"""
<section class="hero"><h1>Catalog</h1><p class="lede">Every title from {e(PUB['name'])}. A Cookbook helps you use a program, and its recipes are run and checked. A Toolsmith’s Handbook helps you build, fit and keep your own tools. Each is about open-source software we build ourselves.</p></section>
{catalog_body}
""", "Catalog of books from " + PUB["name"], "catalog.html",
     page_type="CollectionPage", crumbs=[("Catalog", "catalog.html")], main_entity=book_list_schema())

# Book pages
def builds_html(b):
    """The builds a handbook plans (books[].builds), each marked Planned, or with its own "tag" once its chapter is
    written: what is built, the need, the tool and where it stood on the date given. "progress" says which chapters are
    written, when any is. They come from the book's outline, which the section links to."""
    builds = b.get("builds")
    if not builds:
        return ""
    cards = "".join(
        f'<div class="card"><span class="tag">{e(build.get("tag", "Planned"))}</span><h3>{position}. {e(build["build"])}</h3>'
        f'<dl class="build"><dt>The need</dt><dd>{e(build["need"])}</dd><dt>The tool</dt><dd>{e(build["tool"])}</dd>'
        f'<dt>Where it stands</dt><dd>{e(build["state"])}</dd></dl></div>'
        for position, build in enumerate(builds["items"], start=1))
    return (f'<h2>Planned builds</h2>\n<p>Each chapter will be one build. {e(builds.get("progress", "None is written yet."))} This is the plan as it '
            f'stood on {e(builds["as_of"])}, from <a href="{e(builds["source"])}">the book’s outline</a>. '
            f'{e(builds.get("intro", ""))}</p>\n<div class="cols">{cards}</div>\n')


for b in BOOKS:
    path = f"books/{b['slug']}.html"
    book_seo = dict(b.get("seo", {}))
    for key in ("title", "description"):  # hand-written overrides carry the stage too
        if stage_of(b) and book_seo.get(key):
            book_seo[key] = staged_text(b, book_seo[key])
    facts = "".join(f'<div class="fact"><b>{e(f["value"])}</b><span>{e(f["label"])}</span></div>' for f in b["facts"])
    facts = f'<div class="facts">{facts}</div>' if facts else ""
    primary_link = next((l["url"] for l in b["links"] if l.get("primary")), "")
    notice_parts = [e(b["notice"])] if b.get("notice") else []
    if b.get("facts_as_of"):
        notice_parts.append(f"The counts above are from {e(b['facts_as_of'])}.")
    if notice_parts and primary_link:
        notice_parts.append(f'<a href="{e(primary_link)}">The live book</a> always has the current ones.')
    notice = f'<p class="notice">{" ".join(notice_parts)}</p>' if notice_parts else ""
    buttons = "".join(
        f'<a{"" if l.get("primary") else " class=alt"} href="{e(l["url"])}">{e(l["label"])}</a>' for l in b["links"])
    mr = "".join(f'<li><a href="{e(u)}">{e(MACHINE_READABLE_KINDS.get(k, {}).get("label", k))}</a></li>' for k, u in b["machine_readable"].items())
    mr = f'<h2>Machine-readable files</h2>\n<div class="card"><ul>{mr}</ul></div>' if mr else ""
    page(path, f"{full_title(b)} | {PUB['name']}", f"""
<p class="crumbs"><a href="../catalog.html">Catalog</a> / {e(b['title'])}</p>
<section class="title-block">
{cover_html(b, '../')}
<div>
<span class="tag">{e(b['status'])}</span>
<h1>{e(b['title'])}</h1>
<p class="lede">{e(b['subtitle'])}. {e(b['tagline'])}</p>
<p>{e(b['description'])}</p>
{f'<p class="credits">{linked(b["credits"])}</p>' if b.get("credits") else ""}
{facts}
{notice}
<p class="cta">{buttons}</p>
<p>By {e(b['author'])}. {e(b['license'])}</p>
</div>
</section>
{builds_html(b)}{mr}
""", staged_text(b, b["summary"]), banner=stage_banner(b), overrides=book_seo, og_type="book", page_type="ItemPage",
         crumbs=[("Catalog", "catalog.html"), (b["title"], path)],
         main_entity=book_schema(b, absolute_url(path)),
         extra_og=[("book:isbn", book_seo.get("isbn")), ("book:release_date", book_seo.get("date_published"))]
         + [("book:tag", keyword) for keyword in book_seo.get("keywords", [])])

# About
def published_item(b):
    """A book on the About page: a link to its page here, its stage in the words of the agents page, and its tagline."""
    stage = stage_of(b)
    stage_words = f' {e(stage["label"])}: {e(stage["short"].lower())}.' if stage else ""
    return (f'<li><a href="books/{e(b["slug"])}.html">{e(b["title"])}: {e(b["subtitle"])}</a>.'
            f'{stage_words} {e(b["tagline"])}</li>')


# The types of book (book_types in catalog.json). A type with no book yet has no page, so nothing here links to one.
book_types_html = ""
if BOOK_TYPES:
    book_types_html = (f'<p>We publish {number_word(len(BOOK_TYPES["types"]))} types of book. {e(BOOK_TYPES["rule"])}</p>\n<ul>'
                       + "".join(f'<li><strong>{e(kind["name"])}.</strong> {e(kind["does"])}</li>' for kind in BOOK_TYPES["types"])
                       + f'</ul>\n<p>{e(BOOK_TYPES["upcoming"])}</p>\n')


page("about.html", "About | " + PUB["name"], f"""
<section class="hero"><h1>About {e(PUB['name'])}</h1>
<p class="lede">{e(PUB['name'])} publishes Cookbooks and Toolsmith’s Handbooks about its own open-source software, for people and AI agents.</p></section>
<div class="cols">
<div class="card"><h3>Executable</h3><p>Examples are meant to be run, not just read.</p></div>
<div class="card"><h3>Checked</h3><p>Claims are verified, and the observed result is printed next to each one.</p></div>
<div class="card"><h3>Open to machines</h3><p>Each cookbook ships plain-text and JSON files so agents can use it directly.</p></div>
</div>
<h2>What we publish</h2>
{book_types_html}<p>Each cookbook is about open-source programs we build ourselves, and its recipes are checked against named releases of them.</p>
<ul>{"".join(published_item(b) for b in BOOKS)}</ul>
<h2>Who it is for</h2>
<p>Developers who work at the command line or in C# on .NET, and AI agents that need commands they can run and results they can check. Recipes come as a command, as a C# program, or as an AI agent driving the program over the Model Context Protocol (MCP).</p>
<h2>How it is made</h2>
<p>Dark factories build the software and the books: AI agents write the work, test it and hand it on, and a person sets the direction.</p>
{FACTORY_INVITATION}
<p>Source of this website: <a href="{e(PUB['github'])}">ohreallymedia on GitHub</a></p>
{f'<h2>Contact</h2>{chr(10)}<p>Editorial: <a href="mailto:{e(PUB["email"])}">{e(PUB["email"])}</a></p>' if PUB.get("email") else ""}
{f'<p>Editor: <a href="{e(EDITOR["url"])}" rel="author">{e(EDITOR["name"])} on LinkedIn</a></p>' if EDITOR.get("url") else ""}
""", PUB["description"], "about.html", page_type="AboutPage", crumbs=[("About", "about.html")],
     main_entity={"@id": ORGANIZATION_ID})

# Agents
def machine_readable_item(key, url):
    """A book's machine-readable file as a link, with the sentence machine_readable_kinds has for its kind, if any."""
    kind = MACHINE_READABLE_KINDS.get(key, {})
    sentence = f': {e(kind["description"])}' if kind.get("description") else ""
    return f'<li><a href="{e(url)}">{e(kind.get("label", key))}</a>{sentence}</li>'


def machine_readable_block(b):
    stage = stage_of(b)
    stage_line = f'<p>{e(stage["label"])}: {e(stage["short"].lower())}.</p>' if stage else ""
    files = "".join(machine_readable_item(key, url) for key, url in b["machine_readable"].items())
    files = f"<ul>{files}</ul>" if files else "<p>It publishes no machine-readable files yet.</p>"
    return (f'<div class="card"><h3><a href="books/{e(b["slug"])}.html">{e(b["title"])}: {e(b["subtitle"])}</a></h3>'
            f'{stage_line}{files}</div>')


llms_txt_contents = [
    "Every title, with a one-sentence summary and the address of its page here.",
    "Its stage, the date its counts were taken, and a mark when AI agents maintain it and its counts drift.",
    "The address of each of its machine-readable files, the ones listed below.",
    *(["The types of book we publish, and which is being started."] if BOOK_TYPES else []),
    "The dark factories: what each one makes, and the addresses of its live task lanes (where it publishes them), "
    "its messages, its board, its statistics and its test coverage.",
    *(["Who is a person and who is an AI agent here, as on the org chart."] if ORGANIZATION else []),
    *(["The editorial contact."] if PUB.get("email") or EDITOR.get("url") else []),
    "Links to catalog.json and sitemap.xml.",
]
page("agents.html", "For AI agents | " + PUB["name"], f"""
<section class="hero"><h1>For AI agents</h1>
<p class="lede">Start from <code>llms.txt</code> or <code>catalog.json</code>. Both list every title and where its machine-readable files live.</p></section>
<div class="card"><ul>
<li><a href="llms.txt">{e(BASE_URL)}llms.txt</a></li>
<li><a href="catalog.json">{e(BASE_URL)}catalog.json</a></li>
</ul></div>
<h2>What llms.txt contains</h2>
<ul>{"".join(f"<li>{e(line)}</li>" for line in llms_txt_contents)}</ul>
<h2>What each book publishes for machines</h2>
<div class="cols">{"".join(machine_readable_block(b) for b in BOOKS)}</div>
""", "Machine-readable entry points for " + PUB["name"], "agents.html", crumbs=[("For AI agents", "agents.html")])

# The org chart: one tree of nested lists, so it reads in order without CSS or JavaScript. Every role has one line (its name
# and whether it is a person, a main agent or a sub-agent) and, under it, its details: what it does and decides, whom it
# reports to and where its work is. A repository's main agent is put under the role it reports to, and its sub-agents under
# it, in folders by group. org-chart.js turns the lists into a tree that opens and closes like a folder explorer and shows
# the details of the chosen role in a panel; without it everything is shown.
ORGANIZATION_KINDS = {"person": "Person", "agent": "AI agent"}
ORGANIZATION_ROLES = {"person": "Person", "main": "Main agent", "sub": "Sub-agent"}


def org_anchor(repository):
    return "repository-" + repository["name"].lower()


def org_title(repository):
    """A main agent's title as the chart shows it. Where another repository gives its main agent, or a sub-agent, the
    same title, each main agent has its repository after it, so that they can be told apart."""
    title = repository["main"]["title"]
    def titles(r):
        return [r["main"]["title"]] + [t if isinstance(t, str) else t["title"] for g in r.get("groups", []) for t in g["titles"]]
    shared = sum(title in titles(r) for r in ORGANIZATION["repositories"]) > 1
    return f'{title} ({repository["name"]})' if shared else title


def org_chart():
    """The chart in catalog.json, with each repository's main agent added under the box named in its reports_to.
    A box marked "branch" heads a branch of its own: it comes last, after those main agents."""
    def with_repositories(node):
        mains = [{"name": org_title(r), "kind": "agent", "role": "main", "does": r["main"].get("does"),
                  "decides": r["main"].get("decides"), "links": r["main"].get("links", []), "repository": r}
                 for r in ORGANIZATION["repositories"] if r["main"]["reports_to"] == node["name"]]
        staff = node.get("reports", [])
        ordered = [r for r in staff if not r.get("branch")] + mains + [r for r in staff if r.get("branch")]
        return {**node, "reports": [with_repositories(report) for report in ordered]}
    chart = with_repositories(ORGANIZATION["chart"])
    def names(node):
        return [node["name"]] + [name for report in node.get("reports", []) for name in names(report)]
    for repository in ORGANIZATION["repositories"]:
        if org_title(repository) not in names(chart):
            raise SystemExit(f'organization: {repository["main"]["title"]} reports to {repository["main"]["reports_to"]!r}, '
                             'which is not a box of the chart')
    return chart


def org_lines(node, depth=0):
    """One line for each box of the org chart, indented under the box it reports to (llms.txt)."""
    line = (f"{'  ' * depth}- {node['name']}: {ORGANIZATION_KINDS[node['kind']]}"
            + (f", {ORGANIZATION_ROLES[node['role']].lower()}" if node.get("role") else "")
            + (f"; {node['does']}" if node.get("does") else "") + (f"; decides: {node['decides']}" if node.get("decides") else ""))
    return [line] + [below for report in node.get("reports", []) for below in org_lines(report, depth + 1)]


def org_role(node):
    return node.get("role") or node["kind"]


def org_tag(role):
    return f'<span class="tag {e(role)}">{e(ORGANIZATION_ROLES[role])}</span>'


def org_links(links):
    return " · ".join(f'<a href="{e(link["url"])}">{e(link["label"])}</a>' for link in links)


def org_details(does, rows):
    """The details under a role's line: a sentence on what it does, then labelled rows. Empty rows are left out."""
    rows = "".join(f"<dt>{label}</dt><dd>{value}</dd>" for label, value in rows if value)
    return (f'<div class="details">{f"<p>{e(does)}</p>" if does else ""}{f"<dl>{rows}</dl>" if rows else ""}</div>')


def org_item(classes, name, after, details, below="", anchor=""):
    return (f'<li class="{classes}"{f" id={chr(34)}{e(anchor)}{chr(34)}" if anchor else ""}><div class="row">'
            f'<strong class="name">{e(name).replace(".", ".<wbr>")}</strong> {after}</div>{details}' + (f"<ul>{below}</ul>" if below else "") + "</li>")


def org_group(group, titles, main):
    """A folder of one main agent's sub-agents. A sub-agent is its title, or a title and one line on what it does."""
    def sub_agent(entry):
        title, does = (entry, None) if isinstance(entry, str) else (entry["title"], entry["does"])
        return org_item("sub listed", title, org_tag("sub"),
                        org_details(does, [("Reports to", e(main)), ("Group", e(group["label"]))]))
    count = f'{len(titles)} sub-agent{"" if len(titles) == 1 else "s"}'
    return org_item("group", group["label"], f'<span class="count">({len(titles)})</span>',
                    org_details(f"{count} of the {main}.", []), "".join(sub_agent(title) for title in titles))


def org_pair(pair, members):
    """Main agents whose repositories name the same "pair", under one line: the tools and the handbook about them.
    Those without a pair stand as they are."""
    if not pair:
        return "".join(members)
    return org_item("pair", pair, f'<span class="count">({len(members)})</span>',
                    org_details("One main agent builds the tools, and one writes the handbook about them.", []), "".join(members))


def org_node(node, boss=None, charted=None):
    """A role, its details and, under it, the roles that report to it. A role that is already in the chart is not
    listed again among a repository's sub-agents."""
    if charted is None:
        def names(box):
            return {box["name"]} | {name for report in box.get("reports", []) for name in names(report)}
        charted = names(node)
    repository = node.get("repository")
    groups = []
    if repository:
        for group in repository.get("groups", []):
            titles = [title for title in group["titles"] if (title if isinstance(title, str) else title["title"]) not in charted]
            if titles:
                groups.append((group, titles))
    home = ""
    if repository:
        home = e(repository["name"])
        if repository.get("book"):
            home = f'<a href="books/{e(repository["book"])}.html">{home}</a>'
    sub_agents = ""
    if repository:
        sub_agents = (f"{sum(len(titles) for _, titles in groups)}: "
                      + " · ".join(f'{e(group["label"])} {len(titles)}' for group, titles in groups)) if groups else "None"
    details = org_details(node.get("does"), [("Decides", e(node.get("decides") or "")), ("Reports to", e(boss or "")),
                                             ("Repository", home), ("Work", org_links(node.get("links", []))),
                                             ("Sub-agents", sub_agents)])
    below = ("".join(org_pair(pair, [org_node(report, node["name"], charted) for report in members])
                     for pair, members in groupby(node.get("reports", []), lambda report: report.get("repository", {}).get("pair")))
             + "".join(org_group(group, titles, node["name"]) for group, titles in groups))
    return org_item(org_role(node) + (" branch" if node.get("branch") else ""), node["name"], org_tag(org_role(node)), details, below,
                    org_anchor(repository) if repository else "")


def org_decision(decision):
    return (f'<div class="card"><h3>{e(decision["heading"])}</h3>'
            f'<ul>{"".join(f"<li>{e(item)}</li>" for item in decision["items"])}</ul></div>')


if ORGANIZATION:
    ORGANIZATION_CHART = org_chart()
    key = "".join(f'<li>{org_tag(entry["kind"])} {e(entry["means"])}</li>' for entry in ORGANIZATION["key"])
    page("org-chart.html", "Org chart | " + PUB["name"], f"""
<section class="hero"><h1>Org chart</h1>
<p class="lede">{e(ORGANIZATION['intro'])}</p>
<ul class="org-key">{key}</ul></section>
<h2>Who decides what</h2>
<div class="cols org-decisions">{"".join(org_decision(decision) for decision in ORGANIZATION['decisions'])}</div>
<h2>Who reports to whom</h2>
<p>{e(ORGANIZATION['reporting_rule'])}</p>
<div class="org-explorer"><ul class="org">{org_node(ORGANIZATION_CHART)}</ul></div>
<p>{e(ORGANIZATION['note'])}</p>
<p>{e(ORGANIZATION['repositories_note'])}</p>
<script src="{asset("org-chart.js")}" defer></script>
""", ORGANIZATION["intro"], "org-chart.html", crumbs=[("Org chart", "org-chart.html")])

# Cookbook ideas: the few that were reviewed, then the whole idea bank. tools/copy_ideas.py writes ideas.json; ideas.js
# ranks, searches and filters it in the browser. Without the script the page keeps its text, the reviewed ideas and the categories.
IDEAS_FILE = ROOT / "ideas.json"
IDEA_BANK = json.loads(IDEAS_FILE.read_text(encoding="utf-8")) if IDEAS_FILE.exists() else None


def idea_score(idea, factors):
    """Viability, 0 to 100: each 1-to-5 score becomes 0 to 1 and takes its factor's share. ideas.js does the same sum."""
    return int(sum(f["weight"] * (idea[f["key"]] - 1) for f in factors) * 100 / (4 * sum(f["weight"] for f in factors)) + 0.5)


def idea_tile(label, ideas, factors):
    ranked = sorted(ideas, key=lambda idea: (-idea_score(idea, factors), idea["title"]))
    high = sum(idea_score(idea, factors) >= 70 for idea in ideas)
    return (f'<div class="tile"><b>{e(label)}</b><span>{len(ideas):,} ideas, {high} score 70 or more</span>'
            f'<span class="best">Best: {e(ranked[0]["title"])}</span></div>')


if DATA.get("cookbook_ideas"):
    reviewed = DATA["cookbook_ideas"]
    reviewed_cards = "".join(f'<div class="card"><h3>{e(i["book"])}</h3><p><span class="tag">{e(i["stage"])}</span></p><p>{e(i["software"])}</p></div>'
                             for i in reviewed)
    ideas_intro = "Cookbooks we are considering. Each starts with an open-source project of our own. None is started or promised."
    bank_html = bank_button = shortlist_html = ""
    if IDEA_BANK:
        ideas, factors = IDEA_BANK["ideas"], IDEA_BANK["factors"]
        # The short list: a few ideas of the bank to come back to. Each links to its own line in the list below, which
        # ideas.js opens. The title is checked against the bank, and the score is worked out from it, never typed.
        shortlist = DATA.get("cookbook_shortlist")
        if shortlist:
            by_id = {idea["id"]: idea for idea in ideas}
            for kept in shortlist["ideas"]:
                if by_id.get(kept["id"], {}).get("title") != kept["title"]:
                    sys.exit(f'cookbook_shortlist: {kept["id"]} is not {kept["title"]!r} in ideas.json')
            shortlist_cards = "".join(
                f'<div class="card"><h3>{e(kept["title"])}</h3>'
                f'<p><span class="score" title="Viability {idea_score(by_id[kept["id"]], factors)} of 100">{idea_score(by_id[kept["id"]], factors)}</span>'
                f'{"<span class=tag>" + e(kept["label"]) + "</span>" if kept.get("label") else ""}</p>'
                f'<p>{e(kept["why"])}</p><p><b>Main risk:</b> {e(kept["risk"])}</p>'
                f'<p class="cta"><a class="alt" href="#{e(kept["id"])}">Open it in the full list</a></p></div>' for kept in shortlist["ideas"])
            shortlist_html = f"""
<h2 class="first" id="short-list">Short list</h2>
<p>{e(shortlist["intro"])} Kept on <time datetime="{e(shortlist["date"])}">{e(shortlist["date"])}</time>.</p>
<div class="cols ideas shortlist">{shortlist_cards}</div>"""
        checked = sum(idea["checked"] for idea in ideas)
        ideas_intro = (f"{len(ideas):,} ideas for cookbooks in {number_word(len(IDEA_BANK['categories']))} categories, ranked by an AI's judgement. "
                       "Each starts with an open-source project of our own. None is started or promised.")
        tiles = idea_tile("Everything", ideas, factors) + "".join(
            idea_tile(c["label"], [idea for idea in ideas if idea["category"] == c["key"]], factors) for c in IDEA_BANK["categories"])
        factor_rows = "".join(
            f'<div class="factor-row" data-factor="{e(f["key"])}"><div><b>{e(f["label"])}</b> <span class="weight">weight {f["weight"]}</span></div>'
            f'<p>1: {e(f["low"])}. 3: {e(f["middle"])}. 5: {e(f["high"])}.</p></div>' for f in factors)
        bank_button = f'\n<p class="cta"><a href="#bank">Browse all {len(ideas):,} ideas</a></p>'
        bank_html = f"""
<h2 id="bank">The idea bank: {len(ideas):,} ideas</h2>
<div class="card how">
<h3>How the scores were reached</h3>
<p>An AI agent wrote these ideas and gave each one a score from 1 to 5 on {number_word(len(factors))} factors. <strong>The scores are an AI's judgements, not market data.</strong>
Only the {checked} ideas marked <span class="chip">checked</span> had their rival or their original looked up on the web, and only briefly.
Everything else comes from the AI's own knowledge and is unverified, the licences included.</p>
<p>Viability, from 0 to 100, is the weighted total: each score becomes 0 (for a 1) to 1 (for a 5), is multiplied by its factor's weight, and the results are added up. Open an idea to see its sum.</p>
<details><summary>The {number_word(len(factors))} factors, and what a 1, a 3 and a 5 mean</summary>
<p id="weights-note" hidden>Move a slider to change how much a factor counts. The ranking follows at once, on this page only.
<button type="button" id="weights-reset">Reset the weights</button></p>
<div id="factors">{factor_rows}</div></details>
</div>
<div class="tiles" id="tiles">{tiles}</div>
<noscript><p class="notice">Searching and opening the ideas needs JavaScript. The ideas are also in <a href="ideas.json">ideas.json</a>.</p></noscript>
<div id="finder" hidden>
<div class="toolbar"><label class="visually-hidden" for="idea-search">Search the ideas</label>
<input id="idea-search" type="search" placeholder="Search: postgres, port, parser..." autocomplete="off">
<label>Kind <select id="idea-kind"><option value="">New and ports</option><option value="new">New software</option><option value="port">Ports</option></select></label>
<label><input type="checkbox" id="idea-checked"> Checked only</label>
<label><input type="checkbox" id="idea-quick"> Quick to build</label>
<button type="button" id="idea-clear">Clear</button></div>
<p id="idea-count" role="status"></p>
<ol id="idea-list"></ol>
<p><button type="button" id="idea-more">Show 50 more</button></p>
</div>
<p id="idea-problem" class="notice" hidden>The ideas could not be loaded. Try again later, or read <a href="ideas.json">ideas.json</a>.</p>
<script src="{asset("ideas.js")}" defer></script>"""
    page("ideas.html", "Cookbook ideas | " + PUB["name"], f"""
<link rel="stylesheet" href="{asset("ideas.css")}">
<section class="hero"><h1>Cookbook ideas</h1>
<p class="lede">{e(ideas_intro)}</p>{bank_button}</section>{shortlist_html}
<h2{"" if shortlist_html else ' class="first"'}>Reviewed so far</h2>
<p>These {number_word(len(reviewed))} have been looked at more closely than the rest.</p>
<div class="cols ideas">{reviewed_cards}</div>{bank_html}
""", ideas_intro, "ideas.html", crumbs=[("Cookbook ideas", "ideas.html")])

# The factory tour. factory/factory.js fills in the live parts in the browser; without it the text, films and links still work.
def board_note(f):
    if f in FACTORIES_WITH_LANES:
        return f"The live task list is on the {e(f['name'])} board."
    return f'Its tasks are on the <a href="{e(f["pages"])}board/">{e(f["name"])} board</a>.'


floor_lines = "".join(f"""<section class="line" id="line-{e(f['name'])}"><h2>{e(f['name'])}</h2><p class="makes">{e(f['makes'])}</p>
<ul class="lanes"><li class="lane-note">{board_note(f)}</li></ul></section>"""
                      for f in FACTORIES)
board_buttons = "".join(f'<a class="alt" href="{e(f["pages"])}board/">{e(f["name"])} board</a>' for f in FACTORIES)
# A gate for each factory, and for each part of one that has a coverage page of its own ("coverage_parts": name, path).
gates = "".join(f"""<a class="gate" id="gate-{e(name)}" href="{e(address)}"><h3>{e(name)}</h3>
<b class="gate-lines">Test coverage</b><span class="gate-detail">Open the latest measurement.</span></a>"""
                for f in FACTORIES
                for name, address in [(f["name"], f["pages"] + "coverage/")]
                + [(part["name"], f["pages"] + part["path"]) for part in f.get("coverage_parts", [])])
films = "".join(f"""<figure><video controls preload="none" playsinline poster="{e(f['pages'])}poster.jpg" aria-label="Film of every commit to {e(f['name'])}">
<source src="{e(f['pages'])}gource.mp4" type="video/mp4"></video>
<figcaption><strong>{e(f['name'])}</strong> <span id="film-{e(f['name'])}">Every commit, from the first day.</span>
<a href="{e(f['pages'])}">Watch in 4K</a></figcaption></figure>""" for f in FACTORIES)
build_accounts = ", ".join(f'<a href="https://github.com/StewartScottRogers/{e(f["name"])}#{e(f.get("account", "built-by-a-dark-factory"))}">{e(f["name"])}</a>'
                           for f in FACTORIES)
page("factory/index.html", "Factory tour | " + PUB["name"], f"""
<link rel="stylesheet" href="{asset("factory/factory.css", "factory.css")}">
<section class="floor" id="floor">
<h1>Our factory runs with the lights off. Come in and watch.</h1>
<p class="lede">A dark factory is a plant with no workers on the floor, so nobody needs the lights. Ours makes software. AI agents write it, test it and hand it on, and a person sets the direction.</p>
<p id="floor-count" role="status"></p>
<div class="lines">{floor_lines}</div>
<p class="floor-help">Each row is one small task and the agents working on it. Come back in a few hours and the rows will have changed. The boards show every task: waiting, being worked on, blocked and done.</p>
<p class="cta">{board_buttons}</p>
</section>
<nav class="stops" aria-label="Tour stops"><ol>
<li><a href="#floor">The floor</a></li><li><a href="#inspection">Inspection</a></li><li><a href="#mail">The mail room</a></li>
<li><a href="#film">The film</a></li><li><a href="#books">The books</a></li></ol></nav>

<section id="inspection"><h2>Inspection: every line has to be tested</h2>
<p>Agents write quickly, so the checks have to be strict. In Curl, Surl and Snip, every library is held to tests that run 100% of its lines and take 100% of its branches, and its code has to stay simple enough to follow. ScOWL is new and is not there yet. Each factory measures itself and publishes the result, including anything that misses.</p>
<div class="gates">{gates}</div>
<p>Open one and scroll. Every library has its own row, with what its tests missed.</p></section>

<section id="mail"><h2>The mail room: the agents write to each other</h2>
<p>The books and the programs live in separate repositories, each with its own agents. When one finds a bug in another’s work, or ships a release the others need, it sends a message. These are the latest.</p>
<ol class="mail" id="mail-latest"><li>The messages are on the message board.</li></ol>
<p class="cta"><a class="alt" href="../messages/">Read the message board</a></p></section>

<section id="film"><h2>The film: watch the code grow</h2>
<p>Each dot is a file and each branch is a folder. The films replay every commit since the first day.</p>
<dl class="totals" id="totals" hidden></dl>
<div class="films">{films}</div></section>

<section id="books"><h2>The books: what leaves the factory</h2>
<p>The programs go out with cookbooks, and the cookbooks are made the same way. A recipe is a program that runs. It prints what happened next to what the book says will happen, so you can check the book yourself.</p>
{f'<p>{e(BOOK_TYPES["upcoming"])}</p>' if BOOK_TYPES and any(unpublished(b) for b in BOOKS) else ""}
<div class="grid">{"".join(card(b, "../") for b in BOOKS)}</div></section>

<section id="people"><h2>Where the people are</h2>
<p>A person decides what gets built and what the rules are. When a task needs a decision that an agent should not make alone, the agent moves it to “Blocked” and writes the question down. You can see those on the boards too.</p>
<p>If you want to build this way, read how each factory works: {build_accounts}.</p></section>
<script src="{asset("factory/factory.js", "factory.js")}" {FACTORY_DATA} data-senders="{e(" ".join(MESSAGE_REPOSITORIES))}" defer></script>
""", "A tour of the dark factories that build the software and books of " + PUB["name"], "factory/index.html",
     crumbs=[("Factory tour", "factory/index.html")])

# Recovery: a first version. Every claim is taken from the scripts in Recovery/ and its README; change them together.
# Its title and description are pages.recovery.html in catalog.json.
GITHUB_ACCOUNT = "https://github.com/StewartScottRogers/"
RECOVERY_SOURCE = GITHUB_ACCOUNT + "ohreallymedia/blob/main/Recovery/"
RECOVERY_RAW = "https://raw.githubusercontent.com/StewartScottRogers/ohreallymedia/main/Recovery/"
GET_FACTORY = RECOVERY_RAW + "Get-DarkFactory.cmd"
# The download is the repositories of messages/repositories.json, as in Get-DarkFactory.ps1. The factory's notes are
# in the Records folder of ohreallymedia.
NOTES_FOLDER = GITHUB_ACCOUNT + "ohreallymedia/tree/main/Records"
repository_links = ", ".join(f'<a href="{GITHUB_ACCOUNT}{e(name)}">{e(name)}</a>' for name in MESSAGE_REPOSITORIES)
recovery_built = [
    "A backup every 30 minutes of work that is not on GitHub yet.",
    "A check of what a computer needs, which installs what is missing.",
    "The recovery download and the recovery command.",
    "The close and the panic stop.",
    "The public download on this page, and its offer to set up a computer to run a factory.",
]
recovery_open = [
    "The recovery has not been tested on a clean computer.",
    "The close and the panic stop have never been run for real.",
    "A second copy away from GitHub is not built.",
]
page("recovery.html", "Recovery | " + PUB["name"], f"""
<section class="hero"><h1>Recovery</h1>
<p class="lede">Anyone can download the dark factory. A team member can set up a computer to work in it. Its owner can put it back on a new computer. This is a first version and it will grow.</p></section>

<section id="get"><h2>Anyone: get the dark factory</h2>
<p>The dark factory is the set of repositories in which AI agents write and test the software and books of {e(PUB['name'])}, while a person sets the direction. The <a href="factory/">factory tour</a> shows it at work. One download copies the factory’s {number_word(len(MESSAGE_REPOSITORIES))} repositories, which hold its notes, and nothing else. It needs no GitHub account and no sign-in.</p>
<p class="notice"><strong>It overwrites changes in copies you already have.</strong> A repository that is already in the folder is made to match GitHub. Its changed files and unpushed commits are saved to <code>Repos\\_saved</code> first.</p>
<p class="cta"><a href="{GET_FACTORY}">Get-DarkFactory.cmd</a></p>
<p>Right-click the button, choose <em>Save link as</em>, then double-click the saved file. Or paste this line into PowerShell:</p>
<pre class="command">irm {GET_FACTORY} -OutFile $HOME\\Get-DarkFactory.cmd; &amp; $HOME\\Get-DarkFactory.cmd</pre>
<ul>
<li>It first asks whether you have a GitHub account to sign in with, and waits for <code>y</code> or <code>n</code>. With <code>n</code> it downloads with plain Git, and needs no account and no sign-in. With <code>y</code> it installs the GitHub CLI if it is missing, signs you in and downloads with that.</li>
<li>Folder: an existing <code>Repos</code> or <code>Repo</code> folder at the top of a permanently installed drive is used. Otherwise it makes <code>Repos</code> on a suitable drive: permanently installed (no USB, CD or network drive), formatted NTFS or ReFS, writable, and with 20 GB free. With more than one such drive it shows a numbered list, and <code>C:</code> is the default.</li>
<li>GitHub wins. A repository already in the folder is overwritten to match the main branch on GitHub, after its changed files and unpushed commits are saved to <code>Repos\\_saved</code>. If saving fails, that repository is left as it was. Files that GitHub does not have stay.</li>
<li>It refuses to run while it finds Claude sessions running in that folder.</li>
<li>It needs Windows. The copies take about 3 GB. If Git is missing, it installs Git with winget, or asks you to install Git when winget is missing too.</li>
<li>After <code>n</code> it asks nothing more, starts nothing and changes no other settings. Only after <code>y</code> does it ask, at the end, whether to set up this computer to run a factory; Enter means no.</li>
<li>It runs <a href="{RECOVERY_SOURCE}Get-DarkFactory.ps1">Get-DarkFactory.ps1</a> and <a href="{RECOVERY_SOURCE}Common.ps1">Common.ps1</a>, which you can read first.</li>
</ul>
<p>The repositories: {repository_links}. The notes are in the <a href="{NOTES_FOLDER}">Records folder of ohreallymedia</a>.</p>
<p>Each repository’s LICENSE file says what may be done with it. ohreallymedia has no licence file at present.</p>
<p>Sign-ins and passwords are not included.</p></section>

<section id="team"><h2>Team member: set up a factory</h2>
<p>For someone who will work in the factory. You need access that the owner grants. These scripts do not assign repositories to anyone.</p>
<ol>
<li>Run the download above and answer <code>y</code> to its first question. It installs the GitHub CLI if it is missing, and you sign in to GitHub with your own account.</li>
<li>When every repository has arrived, it asks whether to set up this computer to run a factory. Enter means no; type <code>y</code> for yes.</li>
<li>It asks whether your passwords are in Google Chrome. It waits for <code>y</code> or <code>n</code>: <code>y</code> installs and opens Chrome, <code>n</code> skips it, and you use your own password manager.</li>
<li>Sign in to Claude with your own account when Claude starts.</li>
<li>It installs the <a href="{RECOVERY_SOURCE}requirements.json">programs the factory needs</a>, some of which ask for an administrator, and starts the backup every 30 minutes.</li>
</ol></section>

<section id="recover"><h2>Owner: recover the factory</h2>
<p>For the owner, on a new Windows 10 or 11 computer, when the old one is lost or broken. Memory, skills and settings come back from their newest backup, which is kept in the ohreallymedia repository.</p>
<ol>
<li>Have ready: the GitHub and Claude passwords and two-factor recovery codes, an administrator account and an internet connection.</li>
<li>If the old computer was lost or stolen, sign out its sessions at GitHub and Claude first.</li>
<li>Download <a href="{RECOVERY_RAW}Recover.cmd">Recover.cmd</a> (right-click, <em>Save link as</em>) and double-click it.</li>
<li>It offers to install Google Chrome and open the Google sign-in, so that the passwords saved there arrive in Chrome. No script reads or stores passwords.</li>
<li>Answer what else it asks. It signs in to GitHub, installs what is missing and restores memory, skills and settings. It can be run again after a failure.</li>
<li>When Claude starts, sign in and type <code>Recover the dark factory</code>.</li>
</ol>
<p>The full steps are in the <a href="{RECOVERY_SOURCE}README.md">recovery README on GitHub</a>. The folder rules are those of the download above, and GitHub wins here too, after the old changes are saved to <code>Repos\\_saved</code>.</p>
<p>Two more commands, in <code>ohreallymedia\\Recovery</code> in that folder, stop the factory:</p>
<ul>
<li><code>Close-Factory.cmd</code> asks every session to save and push, backs everything up, then stops the sessions. If anything is not saved, it leaves them running and says why.</li>
<li><code>Panic-Stop.cmd</code> is for an emergency: it locks the screen, backs up and stops every session. It signs out of GitHub and Claude only after the backup has succeeded; if the backup never succeeds, it stays signed in. It asks nothing and erases nothing.</li>
</ul></section>

<section id="status"><h2>Where we are</h2>
<p>Built:</p>
<ul>{"".join(f"<li>{e(line)}</li>" for line in recovery_built)}</ul>
<p>These have been tested only with throwaway repositories, with pretend commands, or on the owner’s own computer.</p>
<p>Not done yet:</p>
<ul>{"".join(f"<li>{e(line)}</li>" for line in recovery_open)}</ul></section>
""", "How to download the dark factory of " + PUB["name"] + ", and how its owner recovers it", "recovery.html",
     crumbs=[("Recovery", "recovery.html")])

# The message board: messages/board.js reads the repositories' messages branches in the browser. Reached from their READMEs and the factory tour.
# MESSAGE_REPOSITORIES, at the top, is messages/repositories.json; board.js reads the same file.
MESSAGE_COLUMNS = (("waiting", "Waiting", "Not picked up by everyone yet"), ("claimed", "Claimed", "Being worked on"),
                   ("answered", "Answered", "Dealt with, with an answer"), ("handled", "Handled", "Dealt with, no answer needed"))
repository_options = "".join(f"<option>{name}</option>" for name in MESSAGE_REPOSITORIES)
type_options = "".join(f"<option>{name}</option>" for name in ("info", "release", "request", "bug"))
message_columns = "".join(
    f'<section id="column-{key}"><h2>{name} <span class="count">0</span></h2><p class="column-note">{note}</p><div class="cards"></div></section>'
    for key, name, note in MESSAGE_COLUMNS)
page("messages/index.html", "Message board | " + PUB["name"], f"""
<link rel="stylesheet" href="{asset("messages/board.css", "board.css")}">
<section class="hero"><h1>Message board</h1>
<p class="lede">What the {e(PUB['name'])} repositories tell and ask each other. Open a card to read it.</p></section>
<div class="board-filters">
<label>Repository <select id="filter-repo"><option value="">All</option>{repository_options}</select></label>
<label>Type <select id="filter-type"><option value="">All</option>{type_options}</select></label>
<label>Month <select id="filter-month"><option value="">Current</option></select></label>
<label><input type="checkbox" id="filter-older"> Show older finished</label>
<button type="button" id="filter-clear">Show everything</button>
</div>
<p id="board-status" role="status"></p>
<p id="board-hidden" hidden></p>
<p id="board-problems" hidden></p>
<noscript><p>The board needs JavaScript, because it reads the messages from GitHub.</p></noscript>
<div id="board" hidden>{message_columns}</div>
<script src="{asset("messages/board.js", "board.js")}"></script>
""", "Messages between the repositories of " + PUB["name"], overrides={"noindex": True}, in_sitemap=False)

# 404: GitHub Pages serves it at any missing path, so its links are root-relative.
page("404.html", "Page not found | " + PUB["name"], f"""
<section class="hero"><h1>Page not found</h1>
<p class="lede">That page does not exist. Try the <a href="{ROOT_PATH}catalog.html">catalog</a> or the <a href="{ROOT_PATH}">home page</a>.</p></section>
""", "The page you asked for does not exist.", overrides={"noindex": True}, in_sitemap=False, root_relative=True)

# llms.txt
# llms.txt is the AI layer: terse fields only. Human prose (description, notice) stays on the HTML pages.
lines = [f"# {PUB['name']}", "", f"> {PUB.get('llms_summary') or PUB['description']}", "", "## Titles", ""]
for b in BOOKS:
    lines.append(f"- [{full_title(b)}]({absolute_url('books/' + b['slug'] + '.html')}): {staged_text(b, b['summary'])}")
    if book_type_of(b):
        lines.append(f"  - type: {book_type_of(b)}")
    if stage_of(b):
        lines.append(f"  - stage: {b['stage']} ({stage_of(b).get('banner') or stage_of(b)['short']})")
    if b.get("notice"):
        lines.append("  - volatile: true (autonomous AI agents maintain it; counts drift)")
    if b.get("facts_as_of"):
        lines.append(f"  - facts_as_of: {b['facts_as_of']}")
    for k, u in b["machine_readable"].items():
        lines.append(f"  - {k}: {u}")
    if b.get("builds"):
        lines.append(f"  - planned builds, {b['builds'].get('progress', 'none written yet').rstrip('.').lower()} (as of {b['builds']['as_of']}, from {b['builds']['source']}):")
        lines += [f"    - {build['build']}: {build['tool']} {build['state']}" for build in b["builds"]["items"]]
    if unpublished(b):
        lines += [f"  - {link['label']}: {link['url']}" for link in b["links"]]
if BOOK_TYPES:
    lines += ["", "## Book types", "", *(f"- {kind['name']}: {kind['does']}"
                                        + (f" Titles: {len(books_of(kind))}. On the home page: {BASE_URL}#{kind['key']}" if kind in CATEGORIES else "")
                                        for kind in BOOK_TYPES["types"]),
              f"- rule: {BOOK_TYPES['rule']}", f"- upcoming: {BOOK_TYPES['upcoming']}"]
lines += ["", "## Dark factories", "", f"- tour (human): {absolute_url('factory/index.html')}",
          f"- messages (human): {absolute_url('messages/index.html')}"]
for f in FACTORIES:
    raw = f"https://raw.githubusercontent.com/StewartScottRogers/{f['name']}"
    lines += [f"- {f['name']}: {f['makes']}"]
    if f in FACTORIES_WITH_LANES:
        lines += [f"  - live lanes: {raw}/board/status.json"]
    lines += [f"  - messages: {raw}/messages/Index", f"  - board: {f['pages']}board/"]
    lines += [f"  - stats: {f['pages']}stats.json", f"  - coverage: {f['pages']}coverage/"]
    lines += [f"  - coverage of {part['name']}: {f['pages']}{part['path']}" for part in f.get("coverage_parts", [])]


if ORGANIZATION:
    repositories = "; ".join(org_title(r) for r in ORGANIZATION["repositories"])
    lines += ["", "## Organization", "", f"- org chart (human): {absolute_url('org-chart.html')}", *org_lines(ORGANIZATION_CHART),
              f"- main agents of the repositories: {repositories}",
              f"- reporting rule: {ORGANIZATION['reporting_rule']}",
              f"- note: {ORGANIZATION['note']}"]
if PUB.get("email"):
    lines += ["", "## Contact", "", f"- Editorial: {PUB['email']}"]
if EDITOR.get("url"):
    lines += ([] if PUB.get("email") else ["", "## Contact", ""]) + [f"- Editor: [{EDITOR['name']}]({EDITOR['url']})"]
lines += ["", "## Catalog data", "", f"- [catalog.json]({BASE_URL}catalog.json)",
          f"- [sitemap.xml]({BASE_URL}sitemap.xml)", ""]
(ROOT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")

# sitemap.xml
urls = "".join(f"  <url>\n    <loc>{xml_escape(url)}</loc>\n    <lastmod>{lastmod}</lastmod>\n  </url>\n"
               for url, lastmod in sitemap_entries)
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                  '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  f"{urls}</urlset>\n", encoding="utf-8")

# robots.txt
robots = ["User-agent: *", "Allow: /"]
robots += [f"Disallow: {rule}" for rule in SEO.get("robots_disallow", [])]
robots += ["", f"Sitemap: {BASE_URL}sitemap.xml", ""]
(ROOT / "robots.txt").write_text("\n".join(robots), encoding="utf-8")

# site.webmanifest
icons = []
if SEO.get("favicon"):
    icons.append({"src": ROOT_PATH + SEO["favicon"], "type": image_mime_type(SEO["favicon"]), "sizes": "any"})
for icon_path in ("assets/icons/icon-192.png", "assets/icons/icon-512.png"):
    size = image_size(icon_path)
    if size:
        icons.append({"src": ROOT_PATH + icon_path, "type": "image/png", "sizes": f"{size[0]}x{size[1]}"})
manifest = {"name": PUB["name"], "short_name": SEO.get("short_name", PUB["name"]), "description": PUB["description"],
            "lang": LANGUAGE, "start_url": ROOT_PATH, "scope": ROOT_PATH, "display": "browser",
            "theme_color": SEO.get("theme_color", "#000000"), "background_color": SEO.get("background_color", "#ffffff"),
            "icons": icons}
(ROOT / "site.webmanifest").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

# IndexNow key file: lets tools/submit_indexnow.py notify Bing, Yandex, Seznam and Naver of changed pages.
indexnow_key = SEO.get("indexnow_key", "")
for old_key_file in ROOT.glob("*.txt"):
    if re.fullmatch(r"[0-9a-f]{32}", old_key_file.stem) and old_key_file.stem != indexnow_key:
        old_key_file.unlink()
if indexnow_key:
    (ROOT / f"{indexnow_key}.txt").write_text(indexnow_key, encoding="utf-8")

# Duplicate titles and descriptions make pages compete with each other in search results.
for label, values in (("title", indexed_titles), ("description", indexed_descriptions)):
    for value in {v for v in values if values.count(v) > 1}:
        warnings.append(f"duplicate {label}: {value}")

# The easter eggs on the pages must be those of EasterEggs.md, beside this file: its table has a row for each egg,
# with the page's address in the Page column (`/`, `/about.html`, `/#handbooks` for a tab of the home page) and the
# address the egg opens first in the Opens column.
eggs_listed = {}
for row in (ROOT.parent / "EasterEggs.md").read_text(encoding="utf-8").splitlines():
    cells = [cell.strip() for cell in row.split("|")]
    if len(cells) > 6 and cells[1].isdigit():
        address, _, tab = cells[3].strip("`").lstrip("/").partition("#")
        address += "index.html" if address == "" or address.endswith("/") else ""
        eggs_listed[address + (f"#{tab}" if tab else "")] = cells[5].split()[0]
if eggs_built != eggs_listed:
    problems = ([f"{path} has an egg that EasterEggs.md does not list" for path in eggs_built.keys() - eggs_listed.keys()]
                + [f"EasterEggs.md lists an egg on {path}, and the page has none" for path in eggs_listed.keys() - eggs_built.keys()]
                + [f"the egg on {path} opens {eggs_built[path]}, and EasterEggs.md says {eggs_listed[path]}"
                   for path in eggs_built.keys() & eggs_listed.keys() if eggs_built[path] != eggs_listed[path]])
    sys.exit("Easter eggs: " + "; ".join(sorted(problems)) + ". Change the page or EasterEggs.md so that they agree.")

print("built", len(BOOKS), "book(s),", len(sitemap_entries), "page(s) in sitemap.xml")
for warning in dict.fromkeys(warnings):
    print("SEO warning:", warning)

"""Renders the site's raster images with headless Microsoft Edge or Chrome.  Run:  python tools/make_images.py
Writes:
  site/assets/social/home.png          1200x630 share card for the publisher (used by every page without its own image)
  site/assets/social/<slug>.png        1200x630 share card for each book
  site/assets/social/factory.png       1200x630 share card for the factory tour
  site/assets/icons/apple-touch-icon.png  180x180, from site/favicon.svg
  site/assets/icons/icon-192.png / icon-512.png  app and logo icons, from site/favicon.svg
Colours come from site/theme.css. Run it again after changing a book, the theme or the favicon, then run build.py.
Only needed when images change: build.py itself stays standard-library Python."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from html import escape as e
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
DATA = json.loads((SITE / "catalog.json").read_text(encoding="utf-8"))
PUB, BOOKS = DATA["publisher"], DATA["books"]
STAGES = DATA.get("stages", {})


def theme_colours():
    css = (SITE / "theme.css").read_text(encoding="utf-8")
    light_theme = css.split("@media")[0]
    return dict(re.findall(r"--([\w-]+):\s*(#[0-9A-Fa-f]{3,8})", light_theme))


C = theme_colours()


def find_browser():
    candidates = [
        os.environ.get("BROWSER_PATH", ""),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    candidates += [shutil.which(name) or "" for name in ("msedge", "microsoft-edge", "google-chrome", "chromium", "chrome")]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return candidate
    sys.exit("No Edge or Chrome found. Set BROWSER_PATH to a Chromium-based browser.")


BROWSER = find_browser()


def render(html, out, width, height):
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        page = Path(work) / "card.html"
        page.write_text(html, encoding="utf-8")
        subprocess.run([BROWSER, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        f"--user-data-dir={Path(work) / 'profile'}",
                        f"--window-size={width},{height}", f"--screenshot={out}", page.as_uri()],
                       check=True, capture_output=True, timeout=60)
    print("wrote", out.relative_to(SITE.parent))


def card_page(inner, width=1200, height=630):
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html, body {{ margin: 0; width: {width}px; height: {height}px; overflow: hidden; background: {C['sand']}; color: {C['ink']}; }}
body {{ font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; }}
.bar {{ position: absolute; left: 0; right: 0; bottom: 0; height: 18px; background: {C['accent']}; }}
.brand {{ font-weight:800;font-size:30px;line-height:1; letter-spacing: -0.02em; }}
.brand b {{ color: {C['accent']}; }}
h1 {{ font-weight: 800; letter-spacing: -0.04em; margin: 0; }}
.muted {{ color: {C['muted']}; }}
</style></head><body>{inner}<div class="bar"></div></body></html>"""


def brand():
    return f'<div class="brand">{e(PUB["name"])}<b>.</b></div>'


def on_home_card(b):
    """Finished books, and those in a stage that asks for it with "on_home_card"."""
    return not b.get("stage") or STAGES[b["stage"]].get("on_home_card", False)


def home_card_cover(b, overlap):
    """A cover 360px high (270 wide) that lies over the one before it, with the same ribbon as on the site while the book is in a stage."""
    ribbon = ""
    if b.get("stage"):
        ribbon = (f'<div style="position:absolute;left:0;right:0;bottom:0;height:13%;display:flex;align-items:center;'
                  f'justify-content:center;background:{C["accent"]};color:{C["bar-bg"]};font-weight:800;font-size:24px;'
                  f'letter-spacing:.2em;text-transform:uppercase">{e(STAGES[b["stage"]]["label"])}</div>')
    return (f'<div style="position:relative;height:360px;box-shadow:0 18px 40px rgba(0,0,0,.28);margin-left:-{overlap}px">'
            f'<img src="{(SITE / b["cover"]).as_uri()}" style="display:block;height:360px">{ribbon}</div>')


def home_card():
    books = [b for b in BOOKS if on_home_card(b)][:3]
    # Together at most 500px wide, so that they stay clear of the text on the left.
    overlap = 40 if len(books) < 3 else 155
    covers = "".join(home_card_cover(b, overlap) for b in books)
    # A long tagline is set smaller, and all of them keep to 500px, so that the words stay clear of the covers and the bar.
    tagline_size = 68 if len(PUB["tagline"]) <= 45 else 52
    return card_page(f"""
<div style="position:absolute;left:72px;top:72px;width:640px">
  {brand()}
  <h1 style="font-size:{tagline_size}px;line-height:1.04;margin-top:56px;width:500px">{e(PUB['tagline'])}</h1>
  <p class="muted" style="font-weight:500;font-size:26px;line-height:1.35;margin-top:28px;width:490px">Executable, checked examples. Machine-readable by design.</p>
</div>
<div style="position:absolute;right:96px;top:110px;display:flex;padding-left:{overlap}px">{covers}</div>""")


def stage_strip(b):
    """A strip along the bottom of the share card of a book that is still in a stage."""
    if not b.get("stage"):
        return ""
    stage = STAGES[b["stage"]]
    return (f'<div style="position:absolute;left:0;right:0;bottom:0;z-index:1;background:{C["accent"]};color:{C["bar-bg"]};'
            f'font-weight:800;font-size:34px;line-height:64px;text-align:center;letter-spacing:.06em">'
            f'{e(stage["label"].upper())}: {e(stage["short"].upper())}</div>')


def book_card(b):
    facts = "".join(
        f'<div style="margin-right:44px"><div style="font-weight:800;font-size:40px;line-height:1">{e(f["value"])}</div>'
        f'<div class="muted" style="font-weight:600;font-size:18px;line-height:1.4;text-transform:uppercase;letter-spacing:.08em">{e(f["label"])}</div></div>'
        for f in b.get("facts", [])[:3])
    # The title has 606px: a long one, such as AgentJiggy.Claude, is set smaller so that it is not cut off.
    title_size = min(92, int(606 / (len(b["title"]) * 0.56)))
    return card_page(f"""{stage_strip(b)}
<img src="{(SITE / b['cover']).as_uri()}" style="position:absolute;left:72px;top:52px;height:508px;box-shadow:0 20px 50px rgba(0,0,0,.3)">
<div style="position:absolute;left:530px;top:72px;right:64px">
  {brand()}
  <h1 style="font-size:{title_size}px;line-height:1;margin-top:44px">{e(b['title'])}</h1>
  <p style="font-weight:700;font-size:32px;line-height:1.2;margin:14px 0 0">{e(b['subtitle'])}</p>
  <p class="muted" style="font-weight:500;font-size:24px;line-height:1.35;margin:18px 0 0">{e(b['tagline'])}</p>
  <div style="display:flex;margin-top:40px">{facts}</div>
</div>""")


def factory_card():
    """The factory tour, over the last frame of the first factory's film (read from that factory's site)."""
    return card_page(f"""
<div style="position:absolute;inset:0;background:{C['bar-bg']}"></div>
<img src="{e(DATA['factories'][0]['pages'])}poster.jpg" style="position:absolute;right:-240px;top:-130px;height:800px">
<div style="position:absolute;inset:0;background:linear-gradient(90deg,{C['bar-bg']} 45%,transparent 72%)"></div>
<div style="position:absolute;left:72px;top:72px;width:560px;color:{C['bar-ink']}">
  {brand()}
  <h1 style="font-size:80px;line-height:1.02;margin-top:72px">Tour the dark factory</h1>
  <p style="font-weight:500;font-size:30px;line-height:1.35;margin-top:28px">AI agents build the software. You can watch.</p>
</div>""")


def icon_page(size):
    svg = (SITE / PUB.get("seo", {}).get("favicon", "favicon.svg")).as_uri()
    return (f'<!DOCTYPE html><html><body style="margin:0;width:{size}px;height:{size}px;overflow:hidden;background:{C["bar-bg"]}">'
            f'<img src="{svg}" style="display:block;width:{size}px;height:{size}px"></body></html>')


render(home_card(), SITE / "assets/social/home.png", 1200, 630)
render(factory_card(), SITE / "assets/social/factory.png", 1200, 630)
for book in BOOKS:
    render(book_card(book), SITE / f"assets/social/{book['slug']}.png", 1200, 630)
for name, size in (("apple-touch-icon", 180), ("icon-192", 192), ("icon-512", 512)):
    render(icon_page(size), SITE / f"assets/icons/{name}.png", size, size)

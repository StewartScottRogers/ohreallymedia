"""Tells IndexNow search engines (Bing, Yandex, Seznam, Naver and others) that pages changed.
Run AFTER the site is deployed, because the engines fetch the key file from the live site to check ownership.

  python tools/submit_indexnow.py                     submit every URL in site/sitemap.xml
  python tools/submit_indexnow.py --since 2026-12-01  only URLs whose lastmod is on or after that date
  python tools/submit_indexnow.py --dry-run           print what would be sent

Needs publisher.seo.indexnow_key in catalog.json (32 hex characters) and a build so <key>.txt is in site/.
Google does not use IndexNow: it reads sitemap.xml, submitted once in Google Search Console."""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

SITE = Path(__file__).resolve().parent.parent / "site"
PUBLISHER = json.loads((SITE / "catalog.json").read_text(encoding="utf-8"))["publisher"]
KEY = PUBLISHER.get("seo", {}).get("indexnow_key", "")
BASE_URL = PUBLISHER["site_url"].rstrip("/") + "/"
ENDPOINT = "https://api.indexnow.org/indexnow"

arguments = argparse.ArgumentParser(description=__doc__.splitlines()[0])
arguments.add_argument("--since", help="only submit URLs with lastmod on or after this date (YYYY-MM-DD)")
arguments.add_argument("--dry-run", action="store_true", help="print the request instead of sending it")
options = arguments.parse_args()

if not re.fullmatch(r"[0-9a-f]{32}", KEY):
    sys.exit("Set publisher.seo.indexnow_key in site/catalog.json to 32 lowercase hex characters, then run build.py.")
if not (SITE / f"{KEY}.txt").exists():
    sys.exit(f"site/{KEY}.txt is missing. Run build.py and deploy before submitting.")

sitemap = (SITE / "sitemap.xml").read_text(encoding="utf-8")
entries = re.findall(r"<loc>(.*?)</loc>\s*<lastmod>(.*?)</lastmod>", sitemap)
urls = [url for url, lastmod in entries if not options.since or lastmod >= options.since]
if not urls:
    sys.exit("No URLs to submit.")

payload = {"host": urlparse(BASE_URL).hostname, "key": KEY, "keyLocation": f"{BASE_URL}{KEY}.txt", "urlList": urls}
if options.dry_run:
    print(json.dumps(payload, indent=2))
    sys.exit(0)

request = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode("utf-8"), method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(request, timeout=30) as response:
        print(f"IndexNow accepted {len(urls)} URL(s): HTTP {response.status}")
except urllib.error.HTTPError as error:
    reasons = {400: "bad request", 403: "key not valid: is the key file deployed?",
               422: "URLs do not belong to the host, or key mismatch", 429: "too many requests: try later"}
    sys.exit(f"IndexNow rejected the submission: HTTP {error.code} ({reasons.get(error.code, error.reason)})")

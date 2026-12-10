"""Registers the site with Google and Bing, verifies ownership, and submits the sitemap. Then pings IndexNow.
Run:  python tools/submit_search_engines.py            (Google + Bing + IndexNow, whichever have credentials)
      python tools/submit_search_engines.py --only google
      python tools/submit_search_engines.py --no-deploy (stop after writing verification codes; deploy yourself, run again)

Safe to run again: every step is idempotent. Standard-library Python only.

What it does
  1. Gets a verification code from each engine (Google Site Verification API, Bing AddSite) and writes it into
     publisher.seo.verification in site/catalog.json.
  2. If a code changed: runs build.py, commits catalog.json and the rebuilt site, pushes to main, and waits until
     the live site serves the new meta tags.
  3. Asks each engine to verify, adds the Search Console property, and submits sitemap.xml (Bing also gets every
     sitemap URL through SubmitUrlBatch).
  4. Runs tools/submit_indexnow.py (Bing, Yandex, Seznam, Naver).

One-time credentials (kept in tools/.secrets/, which git ignores)
  Google: a Google Cloud project with "Google Site Verification API" and "Google Search Console API" enabled, and an
          OAuth client of type "Desktop app". Download its JSON as tools/.secrets/google_client_secret.json.
          The first run opens a browser to sign in; the refresh token is saved to tools/.secrets/google_token.json.
  Bing:   Bing Webmaster Tools > Settings > API Access > Generate API Key. Put it in the BING_WEBMASTER_API_KEY
          environment variable or in tools/.secrets/bing_api_key.txt."""
import argparse
import base64
import hashlib
import http.server
import json
import os
import re
import secrets
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SITE = REPO / "site"
CATALOG = SITE / "catalog.json"
SECRETS = REPO / "tools" / ".secrets"
GOOGLE_CLIENT_FILE = SECRETS / "google_client_secret.json"
GOOGLE_TOKEN_FILE = SECRETS / "google_token.json"
BING_KEY_FILE = SECRETS / "bing_api_key.txt"
GOOGLE_SCOPES = "https://www.googleapis.com/auth/siteverification https://www.googleapis.com/auth/webmasters"
BING_API = "https://ssl.bing.com/webmaster/api.svc/json/"
LIVE_WAIT_SECONDS = 600


def load_catalog():
    return json.loads(CATALOG.read_text(encoding="utf-8"))


CATALOG_DATA = load_catalog()
BASE_URL = CATALOG_DATA["publisher"]["site_url"].rstrip("/") + "/"
SITEMAP_URL = BASE_URL + "sitemap.xml"


def say(message):
    print(message, flush=True)


def http_json(method, url, body=None, headers=None, form=None):
    """Sends a request and returns the parsed JSON response (or None for an empty body)."""
    data, all_headers = None, dict(headers or {})
    if form is not None:
        data = urllib.parse.urlencode(form).encode()
        all_headers["Content-Type"] = "application/x-www-form-urlencoded"
    elif body is not None:
        data = json.dumps(body).encode()
        all_headers["Content-Type"] = "application/json; charset=utf-8"
    request = urllib.request.Request(url, data=data, method=method, headers=all_headers)
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            text = response.read().decode("utf-8")
    except urllib.error.HTTPError as error:
        raise RuntimeError(f"{method} {url.split('?')[0]} failed: HTTP {error.code} {error.read().decode('utf-8', 'ignore')}")
    return json.loads(text) if text.strip() else None


# ---------------------------------------------------------------- Google

class GoogleClient:
    def __init__(self):
        client = json.loads(GOOGLE_CLIENT_FILE.read_text(encoding="utf-8"))
        self.client = client.get("installed") or client.get("web")
        self.access_token = self._access_token()

    def _access_token(self):
        if GOOGLE_TOKEN_FILE.exists():
            refresh_token = json.loads(GOOGLE_TOKEN_FILE.read_text(encoding="utf-8"))["refresh_token"]
            try:
                return self._token_request(grant_type="refresh_token", refresh_token=refresh_token)["access_token"]
            except RuntimeError:
                say("  Saved Google sign-in expired; signing in again.")
        tokens = self._sign_in()
        SECRETS.mkdir(parents=True, exist_ok=True)
        GOOGLE_TOKEN_FILE.write_text(json.dumps({"refresh_token": tokens["refresh_token"]}), encoding="utf-8")
        return tokens["access_token"]

    def _token_request(self, **fields):
        return http_json("POST", self.client["token_uri"], form={
            "client_id": self.client["client_id"], "client_secret": self.client["client_secret"], **fields})

    def _sign_in(self):
        """OAuth loopback flow with PKCE: opens the browser, catches the redirect on 127.0.0.1."""
        verifier = secrets.token_urlsafe(64)
        challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
        state = secrets.token_urlsafe(16)
        received = {}

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                received.update(urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query))
                self.send_response(200)
                self.send_header("Content-Type", "text/plain; charset=utf-8")
                self.end_headers()
                self.wfile.write(b"Signed in. You can close this tab and return to the terminal.")

            def log_message(self, *args):
                pass

        server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
        redirect_uri = f"http://127.0.0.1:{server.server_port}"
        auth_url = self.client["auth_uri"] + "?" + urllib.parse.urlencode({
            "client_id": self.client["client_id"], "redirect_uri": redirect_uri, "response_type": "code",
            "scope": GOOGLE_SCOPES, "access_type": "offline", "prompt": "consent", "state": state,
            "code_challenge": challenge, "code_challenge_method": "S256"})
        say("  Opening your browser to sign in to Google. If it does not open, visit:\n  " + auth_url)
        webbrowser.open(auth_url)
        while "code" not in received and "error" not in received:
            server.handle_request()
        server.server_close()
        if received.get("state", [""])[0] != state or "code" not in received:
            sys.exit(f"Google sign-in failed: {received.get('error', ['state mismatch'])[0]}")
        return self._token_request(grant_type="authorization_code", code=received["code"][0],
                                   redirect_uri=redirect_uri, code_verifier=verifier)

    def call(self, method, url, body=None):
        return http_json(method, url, body, headers={"Authorization": f"Bearer {self.access_token}"})

    def verification_code(self):
        response = self.call("POST", "https://www.googleapis.com/siteVerification/v1/token",
                             {"site": {"type": "SITE", "identifier": BASE_URL}, "verificationMethod": "META"})
        return re.search(r'content="([^"]+)"', response["token"])[1]

    def verify_and_submit(self):
        self.call("POST", "https://www.googleapis.com/siteVerification/v1/webResource?verificationMethod=META",
                  {"site": {"type": "SITE", "identifier": BASE_URL}})
        say("  Ownership verified.")
        site = urllib.parse.quote(BASE_URL, safe="")
        self.call("PUT", f"https://www.googleapis.com/webmasters/v3/sites/{site}")
        say("  Search Console property added.")
        self.call("PUT", f"https://www.googleapis.com/webmasters/v3/sites/{site}/sitemaps/"
                         + urllib.parse.quote(SITEMAP_URL, safe=""))
        say(f"  Sitemap submitted: {SITEMAP_URL}")


# ---------------------------------------------------------------- Bing

class BingClient:
    def __init__(self, api_key):
        self.api_key = api_key

    def call(self, method_name, body=None):
        url = BING_API + method_name + "?apikey=" + urllib.parse.quote(self.api_key)
        response = http_json("POST" if body is not None else "GET", url, body)
        return response.get("d") if response else None

    def verification_code(self):
        self.call("AddSite", {"siteUrl": BASE_URL})
        site = self._site()
        return "" if site.get("IsVerified") else site["AuthenticationCode"]

    def _site(self):
        for site in self.call("GetUserSites") or []:
            if site["Url"].rstrip("/") == BASE_URL.rstrip("/"):
                return site
        raise RuntimeError(f"Bing did not list {BASE_URL} after AddSite.")

    def verify_and_submit(self):
        if not self._site().get("IsVerified"):
            if not self.call("VerifySite", {"siteUrl": BASE_URL}):
                raise RuntimeError("Bing could not verify the site yet. Wait a few minutes and run again.")
        say("  Ownership verified.")
        self.call("SubmitFeed", {"siteUrl": BASE_URL, "feedUrl": SITEMAP_URL})
        say(f"  Sitemap submitted: {SITEMAP_URL}")
        urls = re.findall(r"<loc>(.*?)</loc>", (SITE / "sitemap.xml").read_text(encoding="utf-8"))[:500]
        self.call("SubmitUrlBatch", {"siteUrl": BASE_URL, "urlList": urls})
        say(f"  {len(urls)} URL(s) submitted for crawling.")


def bing_api_key():
    key = os.environ.get("BING_WEBMASTER_API_KEY", "")
    if not key and BING_KEY_FILE.exists():
        key = BING_KEY_FILE.read_text(encoding="utf-8").strip()
    return key


# ---------------------------------------------------------------- deploy

def git(*args):
    return subprocess.run(["git", *args], cwd=REPO, check=True, capture_output=True, text=True).stdout


def new_verification_codes(codes):
    """The codes that differ from what catalog.json already has."""
    current = load_catalog()["publisher"].get("seo", {}).get("verification", {})
    return {engine: code for engine, code in codes.items() if code and current.get(engine) != code}


def write_verification_codes(changed):
    data = load_catalog()
    data["publisher"].setdefault("seo", {}).setdefault("verification", {}).update(changed)
    CATALOG.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def deploy_and_wait(codes):
    say("Rebuilding the site with the verification tags.")
    subprocess.run([sys.executable, str(REPO / "build.py")], cwd=REPO, check=True)
    git("add", "site")
    git("commit", "-m", "Add search engine verification tags\n\nCommitted by tools/submit_search_engines.py")
    say("Pushing to main (GitHub Pages deploys it).")
    git("push")
    deadline = time.time() + LIVE_WAIT_SECONDS
    while time.time() < deadline:
        try:
            request = urllib.request.Request(BASE_URL + f"?v={int(time.time())}", headers={"Cache-Control": "no-cache"})
            live = urllib.request.urlopen(request, timeout=30).read().decode("utf-8")
            if all(code in live for code in codes.values() if code):
                say("The live site now serves the verification tags.")
                return
        except urllib.error.URLError:
            pass
        say("  Waiting for the deploy to go live...")
        time.sleep(20)
    sys.exit("The verification tags did not appear on the live site within 10 minutes. "
             "Check the deploy with `gh run list`, then run this script again.")


# ---------------------------------------------------------------- main

def main():
    arguments = argparse.ArgumentParser(description="Submit the site to Google, Bing and IndexNow.")
    arguments.add_argument("--only", choices=["google", "bing", "indexnow"], action="append",
                           help="limit to one engine; repeat for several")
    arguments.add_argument("--no-deploy", action="store_true",
                           help="write verification codes but do not commit, push or verify")
    options = arguments.parse_args()
    wanted = set(options.only or ["google", "bing", "indexnow"])

    engines, codes, results = {}, {}, {}
    if "google" in wanted:
        if GOOGLE_CLIENT_FILE.exists():
            engines["google"] = GoogleClient()
        else:
            results["google"] = f"skipped: no {GOOGLE_CLIENT_FILE.relative_to(REPO)} (see the setup notes at the top of this script)"
    if "bing" in wanted:
        if bing_api_key():
            engines["bing"] = BingClient(bing_api_key())
        else:
            results["bing"] = "skipped: no BING_WEBMASTER_API_KEY or tools/.secrets/bing_api_key.txt"

    for name, engine in engines.items():
        say(f"{name.title()}: getting the verification code.")
        try:
            codes[name] = engine.verification_code()
        except RuntimeError as error:
            results[name] = f"failed: {error}"
    engines = {name: engine for name, engine in engines.items() if name in codes}

    changed = new_verification_codes(codes)
    if changed:
        if not options.no_deploy and git("status", "--porcelain", "--", "site").strip():
            sys.exit("site/ has uncommitted changes. Commit them first so this script only commits its own change.")
        write_verification_codes(changed)
        say("Verification codes written to site/catalog.json: " + ", ".join(changed))
        if options.no_deploy:
            sys.exit("Run build.py, deploy, then run this script again to finish verification.")
        deploy_and_wait(codes)

    for name, engine in engines.items():
        say(f"{name.title()}: verifying and submitting.")
        try:
            engine.verify_and_submit()
            results[name] = "done"
        except RuntimeError as error:
            results[name] = f"failed: {error}"

    if "indexnow" in wanted:
        say("IndexNow: submitting the sitemap URLs.")
        indexnow = subprocess.run([sys.executable, str(REPO / "tools" / "submit_indexnow.py")], cwd=REPO)
        results["indexnow"] = "done" if indexnow.returncode == 0 else "failed (see above)"

    say("\nSummary")
    for name, result in results.items():
        say(f"  {name:9} {result}")
    if any(not result.startswith("done") for result in results.values()):
        sys.exit(1)


if __name__ == "__main__":
    main()

"""Takes each book's counts from the book's own published index and writes them into catalog.json.

  python tools/refresh_facts.py            update catalog.json when a count changed (then run build.py)
  python tools/refresh_facts.py --check    print what would change, and write nothing

A book takes part when its machine_readable.index_json and llms_txt are set and it has "facts" to
update, whatever its "stage" (a book just started has no counts to show). The counts are the recipes in that index and
their claims, and the protocols listed under "By protocol" in the book's llms.txt. The index cannot give the
protocols: it names http and https apart, and curl features such as download checksums beside them.
The deploy workflow runs this once a day.

The counts in catalog.json stay as they are when the index cannot be read, or when a new count is missing
or more than a tenth lower than the old one: a book grows, so a big drop means a broken index.
facts_as_of is the day the counts last changed, so an unchanged book does not look like a changed page."""
import argparse
import json
import re
import sys
import urllib.request
from datetime import date
from pathlib import Path

CATALOG = Path(__file__).resolve().parent.parent / "site" / "catalog.json"
SMALLEST_PLAUSIBLE_SHARE = 0.9


def read_text(url):
    request = urllib.request.Request(url, headers={"User-Agent": "refresh-facts/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read().decode("utf-8")


def protocols_listed(llms_text):
    """How many links stand under the "By protocol" heading of a book's llms.txt; 0 without that heading."""
    section = re.search(r"^## By protocol\s*$(.*?)(?=^## |\Z)", llms_text, re.MULTILINE | re.DOTALL)
    return len(re.findall(r"^- \[", section[1], re.MULTILINE)) if section else 0


def published_counts(index_url, llms_url):
    """{fact label: count} from a book's index.json and llms.txt."""
    recipes = json.loads(read_text(index_url))["recipes"]
    return {
        "recipes": len(recipes),
        "checked claims": sum(len(recipe["claims"]) for recipe in recipes),
        "protocols": protocols_listed(read_text(llms_url)),
    }


def as_number(text):
    return int(text.replace(",", ""))


def implausible(old_counts, new_counts):
    """Why the new counts cannot be right, or an empty string."""
    for label, old in old_counts.items():
        new = new_counts.get(label, 0)
        if new < old * SMALLEST_PLAUSIBLE_SHARE or new == 0:
            return f"{label} went from {old:,} to {new:,}"
    return ""


def refresh(book):
    """Update one book's facts in place. True when something changed."""
    if not book.get("facts"):
        return False
    machine_readable = book.get("machine_readable", {})
    index_url, llms_url = machine_readable.get("index_json"), machine_readable.get("llms_txt")
    if not index_url or not llms_url:
        return False
    try:
        counts = published_counts(index_url, llms_url)
    except (OSError, ValueError, KeyError, TypeError) as problem:
        print(f"WARNING {book['slug']}: kept the old counts; {index_url} or {llms_url} could not be read: {problem}", file=sys.stderr)
        return False

    known_facts = [fact for fact in book["facts"] if fact["label"] in counts]
    problem = implausible({fact["label"]: as_number(fact["value"]) for fact in known_facts}, counts)
    if problem:
        print(f"WARNING {book['slug']}: kept the old counts; {problem}", file=sys.stderr)
        return False

    changed = False
    for fact in known_facts:
        old, new = fact["value"], f"{counts[fact['label']]:,}"
        if old == new:
            continue
        print(f"{book['slug']}: {fact['label']} {old} -> {new}")
        fact["value"] = new
        # The summary quotes a count in its sentence, as "1,036 executable recipes".
        if fact["label"] == "recipes":
            book["summary"] = book["summary"].replace(f"{old} ", f"{new} ", 1)
        changed = True
    if changed:
        book["facts_as_of"] = date.today().isoformat()
    return changed


def main():
    parser = argparse.ArgumentParser(description="Take each book's counts from its published index.")
    parser.add_argument("--check", action="store_true", help="print what would change, and write nothing")
    check_only = parser.parse_args().check
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    changed = [refresh(book) for book in catalog["books"]]
    if not any(changed):
        print("no count changed")
        return
    if not check_only:
        CATALOG.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

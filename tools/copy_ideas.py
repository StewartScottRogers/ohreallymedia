"""Copies the idea bank into site/ideas.json, which the ideas page (build.py, site/ideas.js) reads.

  python tools/copy_ideas.py <folder with the bank's *.jsonl files>     then run build.py
  python tools/copy_ideas.py <folder> --check                           print the counts, and write nothing

The bank is kept in Records/bank in this repository, one file per category and one idea per line. Only the fields named
in TEXT_FIELDS, the six scores and "checked" are copied: nothing else in that folder is read. The build
needs only site/ideas.json, so the site builds without the bank.

The ideas hold text that was partly read from the web. Here it is kept as plain text, a link is kept only when
it is an http or https address, and ideas.js writes every value as text, never as HTML."""
import argparse
import difflib
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

OUTPUT = Path(__file__).resolve().parent.parent / "site" / "ideas.json"
TEXT_FIELDS = ("title", "software", "kind", "original", "url", "licence", "reader", "why", "risk")
KINDS = ("new", "port")
LOOK_ALIKE = 0.86  # how alike two titles must be for the later one to be marked

# What each score means, and its share of the total. The same table the ideas were scored against.
FACTORS = [
    {"key": "demand", "weight": 25, "label": "Demand", "low": "a few specialists",
     "middle": "a common job in one community", "high": "a painful, weekly job for very many developers"},
    {"key": "gap", "weight": 25, "label": "Gap in the market", "low": "good tools and books already exist",
     "middle": "partial answers exist", "high": "no good tool and no good book known"},
    {"key": "checkable", "weight": 15, "label": "Can be checked", "low": "claims depend on opinion, timing or paid services",
     "middle": "most recipes can be run", "high": "every recipe runs offline and gives the same answer"},
    {"key": "fit", "weight": 10, "label": "Fits what we have", "low": "unrelated to what we have built",
     "middle": "related", "high": "builds directly on our software or our factories"},
    {"key": "ease", "weight": 10, "label": "Ease of building", "low": "years",
     "middle": "a few months of agent work", "high": "a few weeks"},
    {"key": "durability", "weight": 15, "label": "Stays useful", "low": "stale within a year",
     "middle": "some upkeep", "high": "still right in ten years"},
]
CATEGORIES = {"databases": "Databases and SQL", "testing": "Testing and quality", "agents": "AI agents",
              "networking": "Networking and web", "commandline": "Command line", "formats": "Parsers and formats",
              "security": "Security and reliability", "devops": "Build and DevOps", "dotnet": ".NET ports",
              "frontier": "Frontier"}


def plain(value):
    """One line of text without control characters."""
    return " ".join("".join(c for c in str(value) if c.isprintable() or c.isspace()).split())


def web_address(value):
    """The address when it is an ordinary web link, otherwise nothing."""
    address = plain(value)
    try:
        parts = urlparse(address)
    except ValueError:
        return ""
    return address if parts.scheme in ("http", "https") and parts.netloc and " " not in address else ""


def read_bank(folder):
    """Every usable idea, and the places of the lines that could not be used."""
    ideas, unusable = [], []
    for path in sorted(folder.glob("*.jsonl")):
        for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
            if not line.strip():
                continue
            try:
                source = json.loads(line)
                idea = {"id": f"{path.stem}-{number}", "category": path.stem}
                idea.update((field, plain(source.get(field, ""))) for field in TEXT_FIELDS)
                idea["url"] = web_address(source.get("url", ""))
                idea.update((factor["key"], min(5, max(1, int(source[factor["key"]])))) for factor in FACTORS)
                idea["checked"] = source.get("checked") is True
                if not idea["title"] or not idea["software"] or idea["kind"] not in KINDS:
                    raise ValueError("no title, no software or an unknown kind")
            except (ValueError, KeyError, TypeError, AttributeError):
                unusable.append(f"{path.name} line {number}")
                continue
            ideas.append(idea)
    return ideas, unusable


def mark_look_alikes(ideas):
    """Names the earlier idea whose title reads almost the same, so that it is not counted as new."""
    seen = {}
    for idea in ideas:
        name = idea["title"].lower()
        near = difflib.get_close_matches(name, seen, n=1, cutoff=LOOK_ALIKE)
        idea["like"] = seen[near[0]] if near else ""
        seen.setdefault(name, idea["title"])


def main():
    parser = argparse.ArgumentParser(description="Copy the idea bank into site/ideas.json.")
    parser.add_argument("bank", type=Path, help="the folder that holds the bank's *.jsonl files")
    parser.add_argument("--check", action="store_true", help="print the counts and write nothing")
    arguments = parser.parse_args()

    ideas, unusable = read_bank(arguments.bank)
    if not ideas:
        sys.exit(f"no ideas found in {arguments.bank}")
    mark_look_alikes(ideas)
    used = {idea["category"] for idea in ideas}
    categories = [{"key": key, "label": CATEGORIES.get(key, key)} for key in [*CATEGORIES, *sorted(used - set(CATEGORIES))] if key in used]
    text = json.dumps({"factors": FACTORS, "categories": categories, "ideas": ideas}, ensure_ascii=False, separators=(",", ":"))

    print(len(ideas), "ideas in", len(categories), "categories;", sum(idea["checked"] for idea in ideas), "checked;",
          sum(bool(idea["like"]) for idea in ideas), "look like an earlier one;", len(text.encode("utf-8")) // 1024, "KiB")
    for place in unusable:
        print("not used:", place)
    if not arguments.check:
        OUTPUT.write_text(text + "\n", encoding="utf-8")
        print("wrote", OUTPUT)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Check every case study in work/ against the portfolio's content rules.

Usage: python3 tools/check_site.py   (from the repo root; exit 1 on any problem)
"""
import re
import sys
from pathlib import Path

HEADINGS = ["The problem", "What I built", "How it works", "Results", "What I'd do next", "Proof"]
REQUIRED = ["title", "summary", "theme", "order", "adopted"]
THEMES = {"gtm-engineering", "revenue-ops", "ai-systems", "data", "strategy"}
MIN_WORDS, MAX_WORDS = 300, 450
LABEL = re.compile(r'<span class="label (measured|estimate|extrapolation)">')


def parse_front_matter(text):
    if not text.startswith("---\n"):
        return {}, text
    end = text.index("\n---\n", 4)
    fm = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fm[key.strip()] = value.strip()
    return fm, text[end + 5:]


def prose_words(body):
    body = re.sub(r"```.*?```", " ", body, flags=re.S)
    body = re.sub(r"<[^>]+>", " ", body)
    body = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", body)
    body = re.sub(r"^#+ .*$", " ", body, flags=re.M)
    return len(re.findall(r"[A-Za-z0-9][\w'.%$-]*", body))


def sections(body):
    found = {}
    parts = re.split(r"^## (.+)$", body, flags=re.M)
    for i in range(1, len(parts), 2):
        found[parts[i].strip()] = parts[i + 1]
    return [h.strip() for h in re.findall(r"^## (.+)$", body, flags=re.M)], found


def check_case_study(text, root):
    problems = []
    fm, body = parse_front_matter(text)
    for key in REQUIRED:
        if not fm.get(key):
            problems.append(f"front matter missing {key}")
    if fm.get("theme") and fm["theme"] not in THEMES:
        problems.append(f"theme '{fm['theme']}' not one of {sorted(THEMES)}")
    order, found = sections(body)
    if order != HEADINGS:
        problems.append(f"headings must be exactly {HEADINGS}, got {order}")
    if not LABEL.search(found.get("Results", "")):
        problems.append("Results has no figure label (measured, estimate or extrapolation)")
    if "—" in text:
        problems.append("contains an em dash")
    words = prose_words(body)
    if not MIN_WORDS <= words <= MAX_WORDS:
        problems.append(f"{words} prose words, want {MIN_WORDS} to {MAX_WORDS}")
    images = re.findall(r"!\[[^\]]*\]\(/(assets/diagrams/[^)]+)\)", found.get("How it works", ""))
    if not images:
        problems.append("How it works has no diagram")
    for path in images:
        if not (Path(root) / path).is_file():
            problems.append(f"diagram {path} does not exist")
    return problems


def main():
    root = Path.cwd()
    pages = sorted((root / "work").glob("*.md"))
    if not pages:
        sys.exit("no case studies found in work/")
    failed = False
    for page in pages:
        for problem in check_case_study(page.read_text(encoding="utf-8"), root):
            print(f"{page.name}: {problem}")
            failed = True
    index = (root / "index.md").read_text(encoding="utf-8") if (root / "index.md").exists() else ""
    if "—" in index:
        print("index.md: contains an em dash")
        failed = True
    print("FAIL" if failed else f"OK: {len(pages)} case studies")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

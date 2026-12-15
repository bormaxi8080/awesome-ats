"""Produce a stable migration ledger from public Markdown destinations."""
import json
from pathlib import Path
from urllib.parse import urlsplit

from check_links import parse

ROOT = Path(__file__).resolve().parents[1]


def inventory(folder):
    locations = {}
    for page in sorted(folder.glob("*.md")):
        for _, url in parse(page.read_text(encoding="utf-8"))[0]:
            if urlsplit(url).scheme in {"http", "https"}:
                locations.setdefault(url, set()).add(page.stem)
    return {url: sorted(locations[url]) for url in sorted(locations)}


if __name__ == "__main__":
    print(json.dumps(inventory(ROOT / "catalog"), indent=2, ensure_ascii=False))

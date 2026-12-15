"""Render editorial templates and fail on stale generated files."""
import argparse
import re

from check_links import parse
from validate_data import ROOT, check, records

TOKEN = re.compile(r"\{\{([a-z0-9-]+)(?::(url|summary|hosts))?\}\}")


def markdown(text):
    return re.sub(r"([\\|\[\]<>*_\x60])", r"\\\1", text.replace("\n", " "))


def render(data):
    known = check(data)
    seen = set()

    def replace(match):
        key, attr = match.groups()
        item = known[key]
        seen.add(key)
        if attr == "summary":
            return markdown(item["summary"])
        if attr == "hosts":
            return ", ".join(f"`{host}`" for host in item["board_hosts"])
        if attr == "url":
            return item["url"]
        return f"[{markdown(item['name'])}]({item['url']})"

    pages = {}
    for path in sorted((ROOT / "data/pages").glob("*.md.in")):
        body = TOKEN.sub(replace, path.read_text(encoding="utf-8"))
        if "{{" in body or "}}" in body:
            raise ValueError(f"Malformed placeholder in {path}")
        pages[path.stem] = body
    for r in data["resources"]:
        if r["id"] not in seen:
            raise ValueError(f"Missing template link to {r['id']}")
        if r["url"] not in pages[r["section"] + ".md"]:
            raise ValueError(f"Missing primary entry for {r['id']}")
    actual = {url for body in pages.values() for _, url in parse(body)[0]
              if url.startswith(("https://", "http://"))}
    expected = {item["url"] for item in known.values()}
    if actual != expected or known.keys() != seen:
        raise ValueError(f"Unmatched links or placeholders: {actual ^ expected}, {known.keys() ^ seen}")
    return pages


def build(check_only=False):
    pages = render(records())
    stale = []
    for name, text in pages.items():
        dest = ROOT / "catalog" / name
        if check_only:
            if not dest.exists() or dest.read_text(encoding="utf-8") != text:
                stale.append(name)
        else:
            dest.write_text(text, encoding="utf-8")
    if stale:
        raise SystemExit("Rebuild stale pages: " + ", ".join(stale))
    print(f"{len(pages)} catalogue pages {'checked' if check_only else 'built'}")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true")
    build(cli.parse_args().check)

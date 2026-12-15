"""Read and cross-check the catalogue without network access."""
import json
import re
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from check_links import endpoint

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / "data" / f"{name}.json").read_text(encoding="utf-8"))


def records():
    return dict(load("resources"), countries=load("countries"),
                categories=load("categories"), relationships=load("relationships"))


def check(data):
    schema = load("schema")
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    validator.validate({k: v for k, v in data.items()
                        if k not in {"countries", "categories", "relationships"}})
    known = {}
    urls = set()
    sections = {p.name.split(".")[0] for p in (ROOT / "data/pages").glob("*.md.in")}
    for key, country in data["countries"].items():
        if not re.fullmatch(r"[A-Z]{2}|[a-z]+", key) or not country.get("name") or not country.get("region"):
            raise ValueError(f"Invalid market {key}")
    for item in data["resources"] + data["references"]:
        key, url = item["id"], item["url"]
        parsed, _ = endpoint(url)
        canonical = (parsed.hostname, parsed.path.rstrip("/"), parsed.query, parsed.fragment)
        if key in known or canonical in urls:
            raise ValueError(f"Duplicate identifier or destination for {key}")
        known[key] = item
        urls.add(canonical)
    refs = {r["id"] for r in data["references"]}
    hosts = set()
    for r in data["resources"]:
        for host in r.get("board_hosts", []):
            if host in hosts:
                raise ValueError(f"Ambiguous board host {host}")
            hosts.add(host)
        category = data["categories"].get(r["type"])
        if not category or not category.get("group") or not category.get("audience"):
            raise ValueError(f"Unknown category for {r['id']}")
        if r["section"] not in sections or set(r["markets"]) - data["countries"].keys():
            raise ValueError(f"Unknown section or market for {r['id']}")
        if "source" in r and r["source"] not in refs:
            raise ValueError(f"Unknown evidence for {r['id']}")
        if "review" in r and r["review"]["date"] > data["updated"]:
            raise ValueError(f"Review postdates snapshot for {r['id']}")
    edges = set()
    for edge in data["relationships"]:
        pair = edge["from"], edge["to"]
        if (edge["from"] in refs or pair[0] == pair[1] or not edge["label"].strip()
                or set(pair) - known.keys() or pair in edges):
            raise ValueError(f"Invalid relationship {pair}")
        edges.add(pair)
    return known


if __name__ == "__main__":
    catalog = records()
    check(catalog)
    print(f"{len(catalog['resources'])} resources, {len(catalog['references'])} references")

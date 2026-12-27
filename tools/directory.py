"""Generate crawlable catalog pages from the same data as the interactive view."""
from collections import defaultdict
from html import escape as esc
from urllib.parse import quote
import json
import re
from xml.etree import ElementTree as ET


def link(path, name):
    return f'<a href="{esc(path)}">{esc(name)}</a>'


def facts(fields):
    rows = []
    for label, value in fields:
        if value:
            text = ", ".join(value) if isinstance(value, list) else value
            rows.append(f"<dt>{esc(label)}</dt><dd>{esc(text)}</dd>")
    return "<dl>" + "".join(rows) + "</dl>"


def publish_directory(out, data):
    home = (out / "index.html").read_text(encoding="utf-8")
    network = re.search(r'<div class="os-network".*?</div>', home, re.S).group()
    beacon = re.search(r"<script>\s*if \(location.origin.*?</script>", home, re.S).group()
    ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ET.register_namespace("", ns)
    tree = ET.parse(out / "sitemap.xml")
    seen = {node.text for node in tree.iter(f"{{{ns}}}loc")}

    def page(path, name, summary, body, category=None, record=False):
        url = BASE + path
        if url in seen or not re.fullmatch(r"[a-z0-9/-]+/", path):
            raise ValueError(path)
        seen.add(url)
        folder = out / path
        folder.mkdir(parents=True, exist_ok=True)
        root = "../" * path.count("/")
        trail = [(BRAND, ""), ("Categories", "categories/")]
        if category:
            trail.append(category)
        if path == "categories/":
            trail.pop()
        nav = " / ".join(link(root + p, label) for label, p in trail)
        title = name + " · " + BRAND
        schema = {"@context": "https://schema.org", "@type": "WebPage" if record else "CollectionPage",
                  "name": name, "description": summary, "url": url, "inLanguage": "en",
                  "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
                      {"@type": "ListItem", "position": i, "name": label, "item": BASE + p}
                      for i, (label, p) in enumerate(trail + [(name, path)], 1)]}}
        metadata = json.dumps(schema).replace("<", "\\u003c")
        html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="referrer" content="no-referrer">
<title>{esc(title)}</title><link rel="canonical" href="{url}">
<meta name="description" content="{esc(summary)}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(summary)}">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">{metadata}</script>
<link rel="icon" href="{root}{ICON}"><link rel="stylesheet" href="{root}{CSS}">
{beacon}</head><body>{network}<main id="{MAIN}" class="directory">
<nav aria-label="Breadcrumb">{nav}</nav><h1>{esc(name)}</h1><p>{esc(summary)}</p>
{body}</main></body></html>"""
        (folder / "index.html").write_text(html, encoding="utf-8")
        entry = ET.SubElement(tree.getroot(), f"{{{ns}}}url")
        ET.SubElement(entry, f"{{{ns}}}loc").text = url

    groups = defaultdict(list)
    for row in data[ROWS]:
        groups[row[FIELD]].append(row)
    cards = []
    for key in sorted(groups):
        rows = sorted(groups[key], key=lambda r: r["name"].casefold())
        label, slug, about, interactive = category_info(data, key)
        path = f"categories/{slug}/"
        cards.append(f'<article><h2>{link(slug + "/", label)} · {len(rows)}</h2><p>{esc(about)}</p></article>')
        entries = []
        for row in rows:
            rid = row["id"]
            summary, details = profile(data, row)
            entries.append(f'<article><h2>{link("../../resources/" + rid + "/", row["name"])}</h2>'
                           f'<p>{esc(summary)}</p></article>')
            page(f"resources/{rid}/", row["name"], summary, details, (label, path), True)
        page(path, label, f"{len(rows)} entries. {about}",
             link("../../" + interactive, "Filter in the interactive catalog →") +
             '<div class="entries">' + "".join(entries) + '</div>')
    page("categories/", "Categories", INTRO,
         '<div class="entries">' + "".join(cards) + '</div>')
    tree.write(out / "sitemap.xml", encoding="utf-8", xml_declaration=True)



BASE = "https://ats.osintech.dev/"
BRAND = "Awesome ATS"
ICON, CSS, MAIN = "assets/favicon.png", "assets/styles.css", "atsAtlas"
ROWS, FIELD = "resources", "type"
INTRO = "Find hiring platforms, job boards, public portals and career research tools by purpose and audience."


def category_info(data, key):
    info = data["categories"][key]
    about = f'{info["group"]} for {info["audience"].lower()}. Compare destinations, markets and available languages.'
    return key, re.sub("[^a-z0-9]+", "-", key.lower()), about, "?type=" + quote(key)


def profile(data, row):
    rid = row["id"]
    info = data["categories"][row["type"]]
    fields = [("Category", row["type"]), ("Audience", info["audience"]),
              ("Markets", [data["countries"][c]["name"] for c in row["markets"]]),
              ("Languages", row["languages"]), ("Other names", row["aliases"]),
              ("Public job board domains", row.get("board_hosts"))]
    if row["access"] != "unknown":
        fields.append(("Access", row["access"]))
    body = facts(fields) + link(row["url"], "Visit destination ↗") + " · " + link(
        "../../?open=" + rid, "View sources and compare →")
    links = []
    refs = {ref["id"]: ref for ref in data["references"]}
    for edge in data["relationships"]:
        if rid in (edge["from"], edge["to"]):
            other = edge["to"] if rid == edge["from"] else edge["from"]
            if other in refs:
                links.append(link(refs[other]["url"], refs[other]["name"]))
                continue
            target = next(r for r in data["resources"] if r["id"] == other)
            links.append(link("../" + other + "/", target["name"]))
    if links:
        body += "<h2>Connected resources</h2>" + " · ".join(links)
    return row["summary"], body

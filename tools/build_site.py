"""Build a self-contained directory for GitHub Pages or offline use."""
import json
from datetime import date
from shutil import copyfile, copytree

from build_catalog import build
from directory import publish_directory
from validate_data import ROOT, load, records


def publish(output, data):
    if (ROOT / "data/link-status.json").exists():
        data = dict(data, observations=load("link-status"))
    changes = load("changes")
    ids = {item["id"] for item in data["resources"]}
    for change in changes:
        date.fromisoformat(change["date"])
        if set(change["ids"]) - ids:
            raise ValueError("Unknown change history resource")
    data = dict(data, changes=changes)
    copytree(ROOT / "site", output, dirs_exist_ok=True)
    copyfile(ROOT / "img/buy-me-a-coffee.svg", output / "assets/buy-me-a-coffee.svg")
    page = output / "index.html"
    stamp = date.fromisoformat(data["updated"]).strftime("%d %b %Y")
    page.write_text(page.read_text(encoding="utf-8").replace("@DATE@", stamp), encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    (output / "catalog.json").write_text(payload, encoding="utf-8")
    (output / "js/catalog.js").write_text("window.catalog = " + payload + ";\n", encoding="utf-8")
    publish_directory(output, data)
    (output / ".nojekyll").touch()


if __name__ == "__main__":
    build(check_only=True)
    publish(ROOT / "_site", records())

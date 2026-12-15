"""Publish only dated, coarse web observations for current records."""
import argparse
import json
from datetime import datetime
from urllib.parse import urldefrag

from validate_data import ROOT, records


def snapshot(report, items):
    stamp = datetime.fromisoformat(report["checked_at"])
    if stamp.tzinfo is None:
        raise ValueError("Use a timezone-aware validator report")
    results = {entry["url"]: entry for entry in report["results"]}
    statuses = {}
    for row in items:
        url = urldefrag(row["url"])[0]
        entry = results.get(url, {})
        if entry.get("status") not in {"ok", "redirect", "review", "broken"}:
            raise ValueError(f"No online check for {url}")
        statuses[url] = entry["status"]
    return {"checked_at": stamp.isoformat(), "destinations": statuses}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=argparse.FileType("r", encoding="utf-8"))
    summary = snapshot(json.load(parser.parse_args().report), records()["resources"])
    (ROOT / "data/link-status.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

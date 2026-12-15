"""Rebuild small projected paths from Natural Earth's 1:110m GeoJSON file."""
import json
import sys
from pathlib import Path


def project(features):
    paths = {}
    for feature in features:
        props, geom = feature["properties"], feature["geometry"]
        code = props["ISO_A2_EH"]
        if code == "AQ":
            continue
        polygons = geom["coordinates"]
        if geom["type"] == "Polygon":
            polygons = [polygons]
        parts = []
        for polygon in polygons:
            for ring in polygon:
                points = [f"{(x+180)*3:.1f},{(85-y)*3:.1f}" for x, y in ring]
                parts.append("M" + " ".join(points) + "Z")
        paths[code] = paths.get(code, "") + "".join(parts)
    return paths


if __name__ == "__main__":
    features = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["features"]
    dest = Path(__file__).resolve().parents[1] / "site/assets/world.js"
    paths = json.dumps(project(features), sort_keys=True, indent=2)
    dest.write_text("// Natural Earth 1:110m · public domain · tools/map_paths.py\n"
                    + "window.world = " + paths + ";\n", encoding="utf-8")

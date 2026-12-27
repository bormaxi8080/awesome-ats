import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from build_site import publish
from check_links import ROOT
from validate_data import records


class SiteTests(unittest.TestCase):
    def test_offline_distribution(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            data = records()
            publish(out, data)
            published = json.loads((out / "catalog.json").read_text(encoding="utf-8"))
            self.assertEqual(data["resources"], published["resources"])
            self.assertIn("observations", published)
            html = (out / "index.html").read_text(encoding="utf-8")
            self.assertNotIn("@DATE@", html)
            self.assertEqual(
                (out / "assets/buy-me-a-coffee.svg").read_bytes(),
                (ROOT / "img/buy-me-a-coffee.svg").read_bytes(),
            )
            for name in ["js/catalog.js", "js/app.js", "js/model.js", "assets/styles.css"]:
                self.assertIn("./" + name, html)
                self.assertTrue((out / name).is_file())
            self.assertFalse((out / "data").exists())

    def test_market_filters_and_comparison_links(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            data = records()
            publish(out, data)
            sitemap = (out / "sitemap.xml").read_text()
            for code in {c for r in data["resources"] for c in r["markets"]}:
                path = f"markets/{code.lower()}/"
                self.assertIn(path, sitemap)
                self.assertIn("?country=" + code, (out / path / "index.html").read_text())
            comparison = (out / "compare/greenhouse-vs-lever/index.html").read_text()
            self.assertIn("../../resources/mygreenhouse/", comparison)

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from build_site import publish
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
            for name in ["js/catalog.js", "js/app.js", "js/model.js", "assets/styles.css"]:
                self.assertIn("./" + name, html)
                self.assertTrue((out / name).is_file())
            self.assertFalse((out / "data").exists())

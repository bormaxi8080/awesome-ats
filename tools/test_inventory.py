import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from inventory import ROOT, inventory


class InventoryTests(unittest.TestCase):
    def test_cross_references(self):
        with TemporaryDirectory() as tmp:
            for name in ("a", "b"):
                (Path(tmp) / f"{name}.md").write_text(
                    "[A](https://example.org/) [B](b.md) [C](https://example.org/)")
            self.assertEqual(inventory(Path(tmp)), {"https://example.org/": ["a", "b"]})

    def test_historical_inventory(self):
        ledger = json.loads((ROOT / "data/migration.json").read_text(encoding="utf-8"))
        self.assertEqual(len(ledger), 181)
        self.assertEqual(len({p for pages in ledger.values() for p in pages}), 12)
        current = inventory(ROOT / "catalog")
        for url, pages in ledger.items():
            self.assertLessEqual(set(pages), set(current.get(url, [])), url)

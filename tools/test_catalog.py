import unittest

from jsonschema import ValidationError

from build_catalog import build, render
from validate_data import check, load, records


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.data = records()
        self.first = self.data["resources"][0]

    def test_coverage_and_generated_pages(self):
        known = check(self.data)
        self.assertLessEqual(set(load("migration")), {r["url"] for r in known.values()})
        build(check_only=True)

    def test_duplicates(self):
        self.first["url"] = self.data["resources"][1]["url"].rstrip("/")
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            check(self.data)

    def test_input_validation(self):
        for field, value in [("url", "javascript:bad"), ("url", "https://user@example.com/"),
                             ("markets", ["XX"]), ("source", "unknown-id"),
                             ("review", {"date": "2026-02-30", "scope": "homepage"}),
                             ("type", "irrelevant")]:
            with self.subTest(field=field), self.assertRaises((ValidationError, ValueError)):
                data = records()
                data["resources"][0][field] = value
                check(data)

    def test_ambiguous_board(self):
        self.first["board_hosts"] = ["jobs.ashbyhq.com"]
        with self.assertRaisesRegex(ValueError, "Ambiguous"):
            check(self.data)

    def test_relationships(self):
        self.data["relationships"][0]["to"] = "missing"
        with self.assertRaisesRegex(ValueError, "relationship"):
            check(self.data)

    def test_unpublished(self):
        self.first["id"] = "missing"
        with self.assertRaises((KeyError, ValueError)):
            render(self.data)

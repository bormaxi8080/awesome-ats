import unittest

from link_snapshot import snapshot


class SnapshotTests(unittest.TestCase):
    items = [{"url": "https://example.org/"}]

    def report(self, status):
        return {"checked_at": "2026-12-15T10:00:00+00:00",
                "results": [dict(self.items[0], status=status, reason="diagnostics")]}

    def test_no_diagnostics_in_export(self):
        result = snapshot(self.report("review"), self.items)
        self.assertEqual(result["destinations"], {"https://example.org/": "review"})

    def test_reject_incomplete_or_offline(self):
        for status in ["missing", "skipped"]:
            with self.assertRaises(ValueError):
                snapshot(self.report(status), self.items)

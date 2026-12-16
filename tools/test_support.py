"""Keep the public funding links consistent with the intended recipient."""
from unittest import TestCase
from xml.etree import ElementTree

from check_links import ROOT, parse


SUPPORT = "https://buymeacoffee.com/osintech"
BADGE = "img/buy-me-a-coffee.svg"


class SupportTests(TestCase):
    def test_repository_funding(self):
        funding = (ROOT / ".github/FUNDING.yml").read_text(encoding="utf-8")
        self.assertEqual(funding.strip(), "buy_me_a_coffee: osintech")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        links = [url for _, url in parse(readme)[0]]
        self.assertEqual(links.count(SUPPORT), 2)
        self.assertIn(f"]({BADGE})]({SUPPORT})", readme)

    def test_local_badge(self):
        badge = ElementTree.parse(ROOT / BADGE).getroot()
        self.assertEqual(badge.tag, "{http://www.w3.org/2000/svg}svg")
        self.assertIsNotNone(badge.find("{*}title"))
        for node in badge.iter():
            self.assertNotIn(node.tag.split("}")[-1], ("script", "image", "foreignObject"))
            self.assertFalse(any(attr.endswith("href") for attr in node.attrib))

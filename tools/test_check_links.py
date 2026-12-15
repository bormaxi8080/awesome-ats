"""Deterministic tests. No external requests are made."""

import socket
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import check_links as links


class MarkdownTests(unittest.TestCase):
    def test_inline_reference_image_html_and_bare_links(self):
        text = """## Opening
[listed][source] ![logo](chart.png)
<https://example.org/> https://example.net/path.

[source]: guide.md#roles

<img src="cover.png">

`https://ignored.org`

```
[not a link](absent)
```
"""
        rows, anchors = links.parse(text)
        self.assertEqual(anchors, {"opening"})
        self.assertEqual(rows, [(2, "guide.md#roles"), (2, "chart.png"),
                                (3, "https://example.org/"), (3, "https://example.net/path"),
                                (7, "cover.png")])

    def test_duplicate_unicode_headings_and_custom_anchor(self):
        _, anchors = links.parse('## Équipe & 仕事\n## Équipe & 仕事\n<a id="old"></a>')
        self.assertEqual(anchors, {"équipe--仕事", "équipe--仕事-1", "old"})

    def test_relative_destinations_and_table_line_numbers(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "guide one.md").write_text("## Role\n", encoding="utf-8")
            (root / "README.md").write_text(
                "# Home\n[here](#home) [role](guide%20one.md#role)\n\n"
                "| Link |\n| --- |\n| [gone](guide%20one.md#other) |\n"
                "| [file](missing.md) |\n| [escape](../file) |\n", encoding="utf-8")
            report = links.audit(root, offline=True)
            self.assertEqual(report["counts"], {"ok": 2, "broken": 3})
            self.assertEqual([r["sources"][0] for r in report["results"][2:]],
                             ["README.md:6", "README.md:7", "README.md:8"])
            self.assertEqual(links.exit_code(report, False), 1)

    def test_archive_scope_and_url_deduplication(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "archive").mkdir()
            (root / "archive/README.md").write_text("# Past\n[old](missing.md)")
            (root / "README.md").write_text(
                "[old](archive/README.md#past)\n[one](https://example.org/page#one)\n"
                "[two](https://example.org/page#two)")
            with patch.object(links, "check_web") as web:
                full = links.audit(root, offline=True)
                current = links.audit(root, offline=True, active_only=True)
                web.assert_not_called()
            self.assertEqual(full["counts"]["broken"], 1)
            self.assertEqual(current["counts"], {"ok": 1, "skipped": 1})
            self.assertEqual(current["unique_web_urls"], 1)
            self.assertEqual(len(current["results"][-1]["sources"]), 2)

    def test_reject_unsupported_and_malformed_urls(self):
        for url in ("file:///tmp/a", "javascript:alert(1)", "https://user:p@example.org",
                    "https:///nohost", "http://example.org:8443", "http://[invalid"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                links.endpoint(url)


class WebTests(unittest.TestCase):
    def run_check(self, *responses):
        with patch.object(links, "request", side_effect=responses):
            return links.check_web("https://example.org/jobs", 3)

    def test_status_classes(self):
        for code, expected in ((200, "ok"), (204, "ok"), (404, "broken"), (410, "broken"),
                               (401, "review"), (403, "review"), (429, "review"), (503, "review")):
            with self.subTest(code=code):
                self.assertEqual(self.run_check((code, None, b""))["status"], expected)
        self.assertEqual(self.run_check(socket.timeout())["status"], "review")
        self.assertEqual(self.run_check((200, None, b"<title>Just a moment...</title>"))["status"],
                         "review")

    def test_redirects_and_expired_destinations(self):
        end = (200, None, b"")
        redirect = self.run_check((301, "/list", b""), end)
        self.assertEqual(redirect["status"], "redirect")
        self.assertEqual(redirect["chain"][-1], "https://example.org/list")
        self.assertEqual(self.run_check((302, "/", b""), end)["status"], "review")
        self.assertEqual(self.run_check((307, "/jobs", b""))["status"], "review")
        self.assertEqual(self.run_check((302, None, b""))["status"], "review")
        self.assertEqual(self.run_check((308, "http://example.org/a", b""))["status"], "review")
        self.assertEqual(self.run_check((301, "/gone", b""), (410, None, b""))["status"],
                         "broken")

    def test_no_requests_to_private_destinations(self):
        with patch.object(links.socket, "getaddrinfo", return_value=[
                (0, 0, 0, "", ("127.0.0.1", 80))]), patch.object(links.socket, "create_connection") as dial:
            self.assertEqual(links.check_web("http://localhost/", 2)["status"], "broken")
            dial.assert_not_called()

    def test_tls_keeps_hostname_and_stops_after_a_sample(self):
        with patch.object(links, "public_address", return_value="93.184.216.34"), \
             patch.object(links.socket, "create_connection") as dial, \
             patch.object(links, "TLS") as tls, \
             patch.object(links.http.client, "HTTPConnection") as connection:
            conn = connection.return_value
            response = conn.getresponse.return_value.__enter__.return_value
            response.status = 200
            response.getheader.return_value = "text/html"
            response.read1.return_value = b"<title>Jobs</title>"
            state = links.check_web("https://example.org/list?q=remote", 5)
            self.assertEqual(state["status"], "ok")
            dial.assert_called_once_with(("93.184.216.34", 443), timeout=5)
            tls.wrap_socket.assert_called_once_with(dial.return_value, server_hostname="example.org")
            self.assertEqual(conn.request.call_args.args, ("GET", "/list?q=remote"))
            self.assertEqual(conn.request.call_args.kwargs["headers"]["Host"], "example.org")
            response.read1.assert_called_once_with(8192)
            conn.close.assert_called_once()

    def test_redirect_destination_checked_again(self):
        with patch.object(links, "public_address", side_effect=ValueError("private")), \
             patch.object(links.socket, "create_connection") as dial:
            original = links.request

            def first_page(url, timeout):
                if url == "https://example.org/":
                    return 302, "https://localhost/", b""
                return original(url, timeout)

            with patch.object(links, "request", side_effect=first_page):
                state = links.check_web("https://example.org/", 3)
            self.assertEqual(state["status"], "broken")
            self.assertEqual(state["chain"][-1], "https://localhost/")
            dial.assert_not_called()

    def test_strict_mode(self):
        report = {"counts": {"review": 1}}
        self.assertEqual(links.exit_code(report, False), 0)
        self.assertEqual(links.exit_code(report, True), 1)


if __name__ == "__main__":
    unittest.main()

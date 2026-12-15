"""Run against the built site using a disposable WebKit profile."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


class Local(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def exercise(page, url):
    page.goto(url + "?country=KZ")
    page.wait_for_selector(".rname", timeout=5000)
    assert "Enbek" in page.locator(".rname").all_text_contents()
    page.click('[data-save="enbek"]')
    page.reload()
    page.click("#atsFav")
    assert page.locator(".rname").all_text_contents() == ["Enbek"]
    page.click("#atsAll")
    page.fill("#atsQuery", "Workable")
    page.click('[data-openid="workable"]')
    page.click('[data-related="jobs-by-workable"]')
    assert page.locator(".address a").get_attribute("href") == "https://jobs.workable.com/"
    page.reload()
    assert page.locator(".details").count() == 1
    page.click("#atsClear")
    page.select_option("#atsKind", "Start.me")
    assert "OSINTech Dashboard" in page.locator(".rname").all_text_contents()
    page.click("#atsClear")
    for width in [320, 390, 680, 768, 1024, 1440]:
        page.set_viewport_size({"width": width, "height": 900})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), width
    page.goto((ROOT / "_site/index.html").as_uri())
    assert page.locator(".rname").count() > 0


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(Local, directory=str(ROOT))) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        with sync_playwright() as pw:
            browser = pw.webkit.launch()
            page = browser.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            exercise(page, f"http://127.0.0.1:{server.server_port}/_site/")
            assert not errors, errors
            browser.close()
        server.shutdown()
    print("WebKit checks passed")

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
    page.click('[data-go="country"]')
    page.locator('path[data-market="KZ"]').dispatch_event("click")
    assert "country=KZ" in page.url
    with page.expect_download(timeout=5000) as download:
        page.click(".export summary")
        page.click('[data-export="json"]')
    import json
    exported = json.loads(download.value.path().read_text(encoding="utf-8"))
    assert {r["id"] for r in exported} == {"enbek", "headhunter-kazakhstan"}
    page.click("#atsClear")
    for key in ["workable", "ashby", "frappe-hr", "greenhouse"]:
        page.fill("#atsQuery", key.replace("-", " "))
        page.click(f'[data-openid="{key}"]')
        page.click(f'.details [data-compare="{key}"]')
    assert page.locator(".compare-grid article").count() == 4
    page.click('[data-close="comparison"]')
    page.click("#atsClear")
    page.click('[data-go="trace"]')
    page.fill("#atsTrace", "https://jobs.ashbyhq.com/example?token=discard")
    assert "discard" not in page.url
    page.click('#atsTraceResult [data-related="ashby"]')
    assert "ashbyhq.com" in page.locator(".address").inner_text()
    assert page.locator("#atsTrace").count() == 0
    page.click("#atsClear")
    page.click("#atsNews")
    assert page.locator("#atsPanel article").count() >= 3
    page.click('[data-go="country"]')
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

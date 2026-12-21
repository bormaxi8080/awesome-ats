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


def check_branding(page, url):
    page.goto(url)
    preview = "https://bormaxi8080.github.io/awesome-ats/assets/awesome-ats.png"
    for selector in ('meta[property="og:image"]', 'meta[name="twitter:image"]'):
        assert page.locator(selector).get_attribute("content") == preview
    for rel, size in (("icon", 32), ("apple-touch-icon", 180)):
        icon = page.locator(f'link[rel="{rel}"]')
        assert icon.get_attribute("sizes") == f"{size}x{size}"
        assert icon.evaluate("""async link => {
            const image = new Image();
            image.src = link.href;
            await image.decode();
            return [image.naturalWidth, image.naturalHeight];
        }""") == [size, size]


def check_support(page, url):
    """Verify the actual links without contacting the payment provider."""
    target = "https://buymeacoffee.com/osintech"
    requests = []

    def mock_provider(route):
        requests.append(route.request.url)
        route.fulfill(status=200, content_type="text/html", body="<title>Support test</title>")

    page.context.route("https://buymeacoffee.com/**", mock_provider)
    page.goto(url)
    header = page.locator("header .support-link")
    footer = page.locator("section.support a")
    for scheme in ("light", "dark"):
        page.emulate_media(color_scheme=scheme)
        for width in (320, 390, 480, 481, 671, 800, 801, 1200):
            page.set_viewport_size({"width": width, "height": 800})
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width, scheme)
            for button in (header, footer):
                assert button.is_visible()
                assert button.locator("img").evaluate("img => img.naturalWidth === 200")
                assert button.bounding_box()["height"] >= 44
                assert button.get_attribute("href") == target
                assert button.get_attribute("target") == "_blank"
                assert {"noopener", "noreferrer"} <= set(button.get_attribute("rel").split())
                assert button.get_attribute("aria-label")
    assert not requests
    for button in (header, footer):
        with page.context.expect_page(timeout=5000) as opened:
            button.click(timeout=5000)
        tab = opened.value
        tab.wait_for_url(target, timeout=5000)
        assert tab.evaluate("window.opener === null")
        assert tab.evaluate("document.referrer === ''")
        tab.close()
    assert requests == [target, target]
    page.context.unroute("https://buymeacoffee.com/**", mock_provider)


def exercise(page, url):
    page.goto(url + "?collection=ru-world")
    assert page.locator('[data-pick="ru-world"]').get_attribute("aria-pressed") == "true"
    page.click('[data-go="country"]')
    page.locator('path[data-market="RS"]').dispatch_event("click")
    assert "country=RS" in page.url
    assert "Radim.rs" in page.locator(".rname").all_text_contents()
    page.goto(url + "?collection=ru-world&country=EE")
    page.click('[data-openid="cv-ee"]')
    assert page.locator('.details a[href="https://www.cv.ee/ru"]').count() == 1
    page.goto(url + "?collection=ru-cities-abroad&q=Батуми")
    page.click('[data-openid="jobox-ge"]')
    assert page.locator('.details a[href="https://jobox.ge/ru/vacancy/batumi"]').count() == 1
    page.goto(url + "?collection=ru-specialties-abroad&country=MD&q=медицина")
    page.click('[data-openid="delucru"]')
    assert page.locator('.details a[href="https://www.delucru.md/ru/jobs/medicine-pharmacy"]').count() == 1
    page.goto(url + "?collection=ru-remote-abroad&country=GE")
    page.click('[data-openid="findjobs-ge"]')
    assert page.locator('.details a[href="https://findjobs.ge/ru/vacancies/remote/"]').count() == 1
    page.goto(url + "?collection=ru-internships-abroad&country=GE")
    assert "Andersen Trainee" in page.locator(".rname").all_text_contents()
    assert page.locator('[data-pick="ru-internships-abroad"]').get_attribute("aria-pressed") == "true"
    page.goto(url + "?collection=russian-abroad&country=GE&type=aggregator")
    assert "FindJobs.ge" in page.locator(".rname").all_text_contents()
    page.click('[data-openid="findjobs-ge"]')
    assert page.locator(".address a").get_attribute("href") == "https://findjobs.ge/ru/"
    page.goto(url + "?collection=ru-regions&q=Тюмень")
    assert "Работа 72" in page.locator(".rname").all_text_contents()
    page.goto(url + "?collection=telegram")
    assert page.locator('[data-pick="telegram"]').get_attribute("aria-pressed") == "true"
    page.fill("#atsQuery", "@product_jobs")
    page.click('[data-openid="tg-product-jobs"]')
    assert page.locator(".address a").get_attribute("href") == "https://t.me/s/product_jobs"
    page.goto(url + "?collection=russian-language")
    assert page.locator('[data-pick="russian-language"]').get_attribute("aria-pressed") == "true"
    page.click('[data-go="country"]')
    page.locator('path[data-market="RU"]').dispatch_event("click")
    assert "country=RU" in page.url
    page.select_option("#atsKind", "Aggregator")
    assert "Finder" in page.locator(".rname").all_text_contents()
    for source, target, destination in [
        ("uzum-uz", "uzum-intern", "https://people.uzum.com/career/ru/internship"),
        ("vk-careers", "vk-internships", "https://internship.vk.company/internship"),
        ("tanger-am", "tanger-am-jobs", "https://tanger.am/ru/vacancies"),
        ("finder-work", "tg-theyseeku", "https://t.me/s/theyseeku"),
        ("ancor", "ancor-jobs", "https://ancor.ru/vacancy/"),
    ]:
        page.goto(url + "?open=" + source)
        page.click(f'.details [data-related="{target}"]')
        assert page.locator(".address a").get_attribute("href") == destination
    page.goto(url + "?open=newhr")
    page.click('.details [data-related="newhr-vacancies"]')
    assert page.locator(".address a").get_attribute("href") == "https://newhr.org/vacancies"
    page.goto(url + "?open=huntflow")
    assert page.locator('.details a[href="https://huntflow.ai/"]').count() == 1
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
    assert {r["id"] for r in exported} == {
        "enbek",
        "headhunter-kazakhstan",
        "tg-it-vacancy-relocation",
        "rabota-kz",
        "qyzmet",
        "finder-kz",
        "staffing-kz",
        "ancor-kz",
        "ancor-kz-jobs",
        "branson-central-asia",
        "tg-jobkz-1",
        "tg-alajob",
        "kaspi-kz",
        "kolesa-kz",
        "baiterek-kz",
        "alina-kz",
        "efes-kz",
        "andersen-trainee",
        "kolesa-academy",
        "baiterek-practice",
        "alina-talent-lab",
        "efes-students",
        "freelance-kz",
        "erkin-work",
        "chikchirik",
        "ekaraganda",
        "kaspi-jumys",
        "fssa-rotations",
        "workbench-kz",
        "taylor-kz",
    }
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
            url = f"http://127.0.0.1:{server.server_port}/_site/"
            check_branding(page, url)
            check_support(page, url)
            exercise(page, url)
            assert not errors, errors
            browser.close()
        server.shutdown()
    print("WebKit checks passed")

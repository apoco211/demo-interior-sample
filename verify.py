import json, time, sys
from playwright.sync_api import sync_playwright

URL = "https://apoco211.github.io/demo-interior-sample/"
OUT = "/workspace/browser"
report = {"console": [], "failed": [], "images": [], "steps": []}

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width":390,"height":844}, device_scale_factor=3,
                        is_mobile=True, has_touch=True,
                        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
    page = ctx.new_page()
    page.on("console", lambda m: report["console"].append(f"{m.type}: {m.text}") if m.type in ("error","warning") else None)
    page.on("pageerror", lambda e: report["console"].append("pageerror: "+str(e)))
    page.on("requestfailed", lambda r: report["failed"].append(f"{r.url} :: {r.failure}"))

    page.goto(URL, wait_until="networkidle")
    page.wait_for_timeout(1200)

    # image integrity
    report["images"] = page.evaluate("""() => Array.from(document.images).map(i => ({
        src: i.getAttribute('src'), ok: i.complete && i.naturalWidth > 0, w: i.naturalWidth, h: i.naturalHeight }))""")

    # fonts / layout metrics
    report["steps"].append({"fontLoaded": page.evaluate("document.fonts.check('16px \\'Noto Serif KR\\'')")})
    report["steps"].append({"bodyScrollW": page.evaluate("document.body.scrollWidth"),
                            "innerW": page.evaluate("window.innerWidth")})

    # HOME
    page.screenshot(path=f"{OUT}/interior-home-390x844.png")
    page.evaluate("window.scrollTo(0, document.body.scrollHeight*0.35)")
    page.wait_for_timeout(700)
    page.screenshot(path=f"{OUT}/interior-home2-390x844.png")

    # PORTFOLIO
    page.click('.tabbar .tab[data-nav="portfolio"]')
    page.wait_for_timeout(900)
    page.screenshot(path=f"{OUT}/interior-portfolio-390x844.png")
    page.evaluate("window.scrollTo(0, 520)")
    page.wait_for_timeout(600)
    page.screenshot(path=f"{OUT}/interior-portfolio-list-390x844.png")

    # filter test
    page.click('.chip[data-filter="상업"]')
    page.wait_for_timeout(500)
    report["steps"].append({"filter상업_cards": page.locator(".pf-card").count()})
    page.click('.chip[data-filter="전체"]')
    page.wait_for_timeout(400)
    report["steps"].append({"filter전체_cards": page.locator(".pf-card").count()})

    # modal test
    page.locator(".pf-card").first.click()
    page.wait_for_timeout(700)
    report["steps"].append({"modalOpen": page.locator("#modal.open").count() == 1,
                            "modalTitle": page.locator("#mTitle").inner_text()})
    page.screenshot(path=f"{OUT}/interior-modal-390x844.png")
    page.click('#modal [data-close]')
    page.wait_for_timeout(400)

    # CONTACT
    page.click('.tabbar .tab[data-nav="contact"]')
    page.wait_for_timeout(800)
    page.screenshot(path=f"{OUT}/interior-contact-390x844.png")

    # ADMIN
    page.click('.tabbar .tab[data-nav="admin"]')
    page.wait_for_timeout(800)
    page.screenshot(path=f"{OUT}/interior-admin-390x844.png")

    # register a portfolio
    page.fill("#fTitle", "테스트 현장 등록")
    page.fill("#fArea", "30평")
    page.fill("#fPeriod", "5주")
    page.fill("#fDesc", "등록 테스트용 설명입니다.")
    page.fill("#fScope", "도배, 조명")
    page.click('.preset[data-src="assets/img/p3.jpg"]')
    page.click(".submit")
    page.wait_for_timeout(900)
    report["steps"].append({"afterAdd_total": page.locator("#statTotal").inner_text(),
                            "afterAdd_new": page.locator("#statNew").inner_text()})
    page.screenshot(path=f"{OUT}/interior-admin-added-390x844.png")

    # check portfolio reflects it
    page.click('.tabbar .tab[data-nav="portfolio"]')
    page.wait_for_timeout(800)
    titles = page.locator(".pf-card h3").all_inner_texts()
    report["steps"].append({"portfolioTitles": titles})
    page.screenshot(path=f"{OUT}/interior-portfolio-added-390x844.png")

    # persistence
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(800)
    report["steps"].append({"afterReload_cards": page.locator(".pf-card").count()})

    # delete test row via admin
    page.click('.tabbar .tab[data-nav="admin"]')
    page.wait_for_timeout(600)
    page.once("dialog", lambda d: d.accept())
    page.click("[data-del]")
    page.wait_for_timeout(600)
    report["steps"].append({"afterDelete_new": page.locator("#statNew").inner_text()})

    # desktop check
    ctx2 = b.new_context(viewport={"width":1440,"height":900}, device_scale_factor=1)
    p2 = ctx2.new_page()
    p2.goto(URL, wait_until="networkidle"); p2.wait_for_timeout(900)
    p2.screenshot(path=f"{OUT}/interior-desktop-1440.png")
    report["steps"].append({"desktopScrollW": p2.evaluate("document.body.scrollWidth")})

    ctx.close(); ctx2.close(); b.close()

print(json.dumps(report, ensure_ascii=False, indent=1))

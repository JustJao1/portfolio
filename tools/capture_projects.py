"""Capture public, anonymous views of the actual published projects."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

targets = {
    "ritmo": ("https://meuritmo.net", ("meu ritmo",)),
    "mobile": ("https://meuritmo.net/download", ("meu ritmo", "android")),
    "forma": ("https://forma-training-three.vercel.app/", ("traincore",)),
    "imovance": ("https://imovel-em-dia-portfolio.vercel.app", ("imovance", "imóvel", "imovel")),
    "doc": ("https://portfolio-suite-jv.vercel.app/doc", ("doc intelligence",)),
    "flow": ("https://portfolio-suite-jv.vercel.app/flow", ("flowengine",)),
    "pulse": ("https://portfolio-suite-jv.vercel.app/pulse", ("pulse monitor",)),
    "freight": ("https://portfolio-suite-jv.vercel.app/freight", ("freight connect",)),
    "api": ("https://portfolio-suite-jv.vercel.app/api", ("api studio",)),
}
output = Path("screenshots")
output.mkdir(exist_ok=True)
results = []
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, args=["--disable-dev-shm-usage"])
    for name, (url, markers) in targets.items():
        context = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1,
                                      locale="pt-BR", color_scheme="dark",
                                      reduced_motion="reduce", accept_downloads=False,
                                      extra_http_headers={"DNT": "1"})
        page = context.new_page()
        try:
            response = page.goto(url, wait_until="domcontentloaded", timeout=45000)
            if not response or response.status >= 400:
                raise RuntimeError("HTTP error")
            page.wait_for_timeout(1600)
            # Explicitly decline optional tracking in this anonymous test session.
            decline = page.get_by_role("button", name="Não permitir estatísticas", exact=True)
            if decline.count() and decline.first.is_visible():
                decline.first.click(timeout=3000)
            else:
                decline = page.get_by_role("button", name="Não permitir", exact=True)
                if decline.count() and decline.first.is_visible():
                    decline.first.click(timeout=3000)
            page.wait_for_timeout(800)
            page.evaluate("document.fonts.ready")
            body = page.locator("body").inner_text(timeout=10000).lower()
            title = page.title().lower()
            if not any(m in body or m in title for m in markers):
                raise RuntimeError("Project identity not found")
            if ("vercel authentication" in body or "deployment protection" in body or
                    "access denied" in body or len(body.strip()) < 80):
                raise RuntimeError("Blocked or incomplete page")
            page.screenshot(path=str(output / (name + ".jpg")), type="jpeg",
                            quality=80, animations="disabled", timeout=15000)
            results.append({"id": name, "url": url, "status": "captured", "title": page.title()})
        except Exception as error:
            results.append({"id": name, "url": url, "status": "unavailable", "reason": str(error)[:160]})
        finally:
            context.close()
    # Inspect actual anonymous mobile layouts; never authenticate with a personal account.
    qa = []
    for name, (url, markers) in targets.items():
        context = browser.new_context(viewport={"width": 390, "height": 844},
                                      device_scale_factor=1, is_mobile=True, has_touch=True,
                                      locale="pt-BR", reduced_motion="reduce",
                                      extra_http_headers={"DNT": "1"})
        page = context.new_page()
        try:
            response = page.goto(url, wait_until="domcontentloaded", timeout=45000)
            if not response or response.status >= 400:
                raise RuntimeError("HTTP error")
            page.wait_for_timeout(1000)
            for label in ("Não permitir estatísticas", "Não permitir"):
                decline = page.get_by_role("button", name=label, exact=True)
                if decline.count() and decline.first.is_visible():
                    decline.first.click(timeout=3000)
                    break
            dims = page.evaluate("""() => ({
                viewport: document.documentElement.clientWidth,
                document: document.documentElement.scrollWidth,
                overflow: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)
            })""")
            # Report geometry, not page content or account information.
            if dims["overflow"] > 2:
                dims["offenders"] = page.evaluate("""() => {
                    const width = document.documentElement.clientWidth;
                    return Array.from(document.querySelectorAll('body *')).map(el => {
                        const r = el.getBoundingClientRect();
                        return {tag: el.tagName.toLowerCase(),
                                class: typeof el.className === 'string' ? el.className.slice(0,120) : '',
                                right: Math.round(r.right), left: Math.round(r.left),
                                excess: Math.round(Math.max(r.right-width,-r.left,0))};
                    }).filter(x => x.excess > 2).sort((a,b) => b.excess-a.excess).slice(0,12);
                }""")
            qa.append({"id": name, "mobile": dims, "status": "review" if dims["overflow"] > 2 else "pass"})
            page.screenshot(path=str(output / (name + "-mobile.jpg")), type="jpeg",
                            quality=75, animations="disabled", timeout=15000)
        except Exception as error:
            qa.append({"id": name, "status": "unavailable", "reason": str(error)[:160]})
        finally:
            context.close()
    context = browser.new_context(viewport={"width": 1440, "height": 900},
                                  device_scale_factor=1, locale="pt-BR",
                                  reduced_motion="reduce", extra_http_headers={"DNT": "1"})
    page = context.new_page()
    try:
        page.goto("https://meuritmo.net/", wait_until="domcontentloaded", timeout=45000)
        page.get_by_role("button", name="Explorar demonstração", exact=True).click(timeout=10000)
        page.locator(".mr-workspace-editorial .mr-page-scene").wait_for(timeout=15000)
        page.locator(".mr-today-summary").wait_for(timeout=10000)
        page.evaluate("document.fonts.ready")
        page.screenshot(path=str(output / "ritmo-workspace.jpg"), type="jpeg",
                        quality=82, animations="disabled", timeout=15000)
        views = []
        for area in ("Agenda", "Gastos", "Notas", "Rotina"):
            page.locator(".sidebar nav").get_by_role("button", name=area, exact=True).click(timeout=5000)
            page.locator(".mr-page-scene").wait_for(timeout=5000)
            views.append({"area": area, "heading": page.locator(".mr-page-scene h1").inner_text()})
        qa.append({"id": "ritmo-workspace", "status": "pass", "views": views,
                   "scope": "anonymous demo, shared interface; not a real authenticated account"})
    except Exception as error:
        qa.append({"id": "ritmo-workspace", "status": "review", "reason": str(error)[:160]})
    finally:
        context.close()
    # Exercise the public tutorial only; no personal accounts or external API requests.
    context = browser.new_context(viewport={"width": 1440, "height": 900},
                                  locale="pt-BR", reduced_motion="reduce",
                                  extra_http_headers={"DNT": "1"})
    page = context.new_page()
    try:
        page.goto(targets["api"][0], wait_until="domcontentloaded", timeout=45000)
        lessons = page.locator("[data-lesson-index]")
        if lessons.count() != 4:
            raise RuntimeError("Expected four direct lesson controls")
        for index in range(4):
            lessons.nth(index).click(timeout=5000)
            if lessons.nth(index).get_attribute("aria-current") != "step":
                raise RuntimeError("Lesson selection did not update")
        toggle = page.locator("#apiGuideToggle")
        toggle.click(timeout=5000)
        if page.locator("#apiLessonBody").is_visible():
            raise RuntimeError("Guide did not collapse")
        toggle.click(timeout=5000)
        if not page.locator("#apiLessonBody").is_visible():
            raise RuntimeError("Guide did not expand")
        qa.append({"id": "api-guide-navigation", "status": "pass", "lessons": 4})
    except Exception as error:
        qa.append({"id": "api-guide-navigation", "status": "review", "reason": str(error)[:160]})
    finally:
        context.close()
    (output / "qa.json").write_text(json.dumps(qa, indent=2, ensure_ascii=False), encoding="utf-8")
    browser.close()
(output / "manifest.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
print(json.dumps(results, ensure_ascii=False))
if not any(r["status"] == "captured" for r in results):
    raise SystemExit("No screenshot could be captured")

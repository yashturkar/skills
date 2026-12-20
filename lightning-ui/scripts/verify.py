"""Check the exported starter with Chromium, without a web server."""

import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("folder", type=Path)
parser.add_argument("--chromium")
parser.add_argument("--screenshots", type=Path)
args = parser.parse_args()
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=args.chromium)
    for width in (1440, 390):
        page = browser.new_page(viewport=dict(width=width, height=960))
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("requestfailed", lambda r: errors.append(r.url))
        page.goto((args.folder / "index.html").resolve().as_uri())
        assert page.evaluate("""async () => {
          const fonts = [...document.fonts];
          await Promise.all(fonts.map(font => font.load()));
          return fonts.length >= 5 && fonts.every(font => font.status === 'loaded');
        }""")
        for theme in ("dark", "light"):
            assert page.locator("html").get_attribute("data-theme") == theme
            assert page.evaluate("document.body.scrollWidth") <= width
            if args.screenshots:
                args.screenshots.mkdir(parents=True, exist_ok=True)
                page.screenshot(
                    path=str(args.screenshots / f"{theme}-{width}.png"), full_page=True
                )
            page.locator("[data-theme-toggle]").click()
        page.locator("tbody button").first.click()
        page.locator("#review").wait_for()
        page.locator("#cursor").press("ArrowRight")
        assert "29 s" in page.locator("#reading").inner_text()
        page.locator('nav a[href="#settings"]').click()
        page.locator("#limit").select_option("45")
        assert page.locator("#over").inner_text() == "1"
        assert not errors, errors
        print(width, "passed")
        page.close()
    browser.close()

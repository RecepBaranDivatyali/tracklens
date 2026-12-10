from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
HTML_URI = (ROOT / "magaza_gorselleri.html").as_uri()
OUT_ROOT = ROOT / "marketing" / "exports"

SCENES = [
    "01-not-following-back",
    "02-zero-password-import",
    "03-history-compare",
    "04-smart-filters-tools",
    "05-easy-4-step-guide",
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    for lang in ("en", "tr"):
        out_dir = OUT_ROOT / lang
        out_dir.mkdir(parents=True, exist_ok=True)

        # 1. Feature Graphic (1024x500)
        page = browser.new_page(viewport={"width": 1024, "height": 500})
        page.goto(f"{HTML_URI}?lang={lang}&export=banner")
        page.locator(".artboard.banner").screenshot(path=str(out_dir / "feature-graphic-1024x500.png"))
        page.close()

        # 2. 5 Phone Screenshots (1080x1920 - Google Play & Huawei)
        page = browser.new_page(viewport={"width": 1080, "height": 1920})
        for scene in SCENES:
            page.goto(f"{HTML_URI}?lang={lang}&export={scene}")
            page.locator(".artboard.phone").screenshot(path=str(out_dir / f"{scene}.png"))
        page.close()

        # 3. 5 iOS App Store Screenshots (1290x2796 - iPhone 6.7"/6.9")
        ios_dir = OUT_ROOT / f"ios-{lang}"
        ios_dir.mkdir(parents=True, exist_ok=True)
        page = browser.new_page(viewport={"width": 1290, "height": 2796})
        for scene in SCENES:
            page.goto(f"{HTML_URI}?lang={lang}&export={scene}&ios=1")
            page.locator(".artboard.phone.ios").screenshot(path=str(ios_dir / f"{scene}.png"))
        page.close()
        # 4. 5 iPad 13-inch Screenshots (2064x2752)
        ipad_dir = OUT_ROOT / f"ipad-{lang}"
        ipad_dir.mkdir(parents=True, exist_ok=True)
        page = browser.new_page(viewport={"width": 2064, "height": 2752})
        for scene in SCENES:
            page.goto(f"{HTML_URI}?lang={lang}&export={scene}&ipad=1")
            page.locator(".artboard.phone.ipad").screenshot(path=str(ipad_dir / f"{scene}.png"))
        page.close()
        print(f"Exported {lang}: 1 feature graphic + {len(SCENES)} Play/Huawei + {len(SCENES)} iOS + {len(SCENES)} iPad (2064x2752)")

    browser.close()

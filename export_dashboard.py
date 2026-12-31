from pathlib import Path
from playwright.sync_api import sync_playwright
import time

BASE_DIR = Path(__file__).resolve().parent
EXPORT_DIR = BASE_DIR / "reports" / "dashboard_exports"
EXPORT_DIR.mkdir(parents=True, exist_ok=True)

DASHBOARD_URL = "http://localhost:8501"

PAGES = {
    "Industry Overview": "industry_overview.png",
    "Fund Performance": "fund_performance.png",
    "Investor Analytics": "investor_analytics.png",
    "SIP & Market Trends": "sip_market_trends.png"
}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)

    page = browser.new_page(
        viewport={"width": 1600, "height": 1000},
        device_scale_factor=1
    )

    page.goto(DASHBOARD_URL, wait_until="networkidle")
    page.wait_for_timeout(4000)

    for page_name, filename in PAGES.items():

        print(f"Capturing: {page_name}")

        radio = page.get_by_text(
            page_name,
            exact=True
        ).first

        radio.click()

        page.wait_for_timeout(3000)

        page.screenshot(
            path=str(EXPORT_DIR / filename),
            full_page=True
        )

        print(f"Saved: {filename}")

    browser.close()

print("\nAll four dashboard screenshots exported successfully.")
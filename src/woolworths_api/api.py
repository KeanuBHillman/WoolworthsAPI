import json
from pathlib import Path

from playwright.sync_api import sync_playwright
from scheme_api import SchemeAPI

STATE_FILE = Path("woolworths_session.json")

# ----------------------------
# 1. Harvest or load session
# ----------------------------
if STATE_FILE.exists():
    # Load saved data
    data = json.loads(STATE_FILE.read_text())

    harvested_cookies = data["cookies"]
    harvested_ua = data["user_agent"]

else:
    print("Woolworths would like to open a browser window to get valid cookies")
    print("Press enter to continue...")
    input()

    # Fresh browser session
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://www.woolworths.com.au/shop")
        page.wait_for_timeout(4000)

        harvested_cookies = {c["name"]: c["value"] for c in context.cookies()}
        harvested_ua = page.evaluate("navigator.userAgent")

        browser.close()

    # Save to disk
    data = {"cookies": harvested_cookies, "user_agent": harvested_ua}

    STATE_FILE.write_text(json.dumps(data, indent=2))


# ----------------------------
# 2. Format Cookie header
# ----------------------------
cookie_string = "; ".join([f"{k}={v}" for k, v in harvested_cookies.items()])


# ----------------------------
# 3. Plug into API
# ----------------------------
woolworthsAPI = SchemeAPI(
    name="Woolworths",
    base_url="https://www.woolworths.com.au/apis",
    timeout=5,
    headers={
        "User-Agent": harvested_ua,
        "Cookie": cookie_string,
        "Referer": "https://www.woolworths.com.au/",
    },
)

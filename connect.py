from playwright.sync_api import sync_playwright

FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSeVoOXd_VmTa-2vTx0n1Gz3p68O470Bu5LPD4IG-GBDtKr-Tg/viewform"

with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")

    context = browser.contexts[0]

    page = None

    # Find the Google Form tab
    for pg in context.pages:
        if "viewform" in pg.url:
            page = pg
            break

    if page is None:
        page = context.new_page()
        page.goto(FORM_URL)

    page.bring_to_front()

    print("Connected to Google Form!")

    page.pause()
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(device_scale_factor=2)
    page.goto("http://localhost:8000")

    # No sleep: each action waits until the page is ready for it
    page.get_by_label("Category").select_option("Headphones")
    page.get_by_label("On sale only").check()

    print(page.get_by_text("products found").inner_text())
    for card in page.get_by_role("article").all():
        name = card.get_by_role("heading").inner_text()
        price = card.get_by_test_id("price").inner_text()
        was = card.get_by_test_id("was").inner_text()
        print(f"{name}: {price} (was {was})")

    page.screenshot(path="shots/step2_filter.png")
    browser.close()

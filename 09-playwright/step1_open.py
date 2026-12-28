from urllib.request import urlopen

from playwright.sync_api import sync_playwright

URL = "http://localhost:8000"

html = urlopen(URL).read().decode()
print("urllib, products found:", html.count("<article"))

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(device_scale_factor=2)
    page.goto(URL)
    cards = page.get_by_role("article")
    print("browser, right after goto:", cards.count())
    cards.first.wait_for()
    print("browser, after rendering:", cards.count())
    page.screenshot(path="shots/step1_shop.png")
    browser.close()

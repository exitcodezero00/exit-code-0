import csv

from playwright.sync_api import sync_playwright

rows = [["name", "price", "stock"]]
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(device_scale_factor=2)
    page.goto("http://localhost:8000")
    cards = page.get_by_role("article")
    next_button = page.get_by_role("button", name="Next")
    number = 1
    while True:
        page.get_by_text(f"Page {number} of").wait_for()
        for card in cards.all():
            name = card.get_by_role("heading").inner_text()
            price = card.get_by_test_id("price").inner_text().lstrip("$")
            stock = card.get_by_test_id("stock").inner_text()
            rows.append([name, price, stock])
        print(f"page done, {len(rows) - 1} products so far")
        if next_button.is_disabled():
            break
        next_button.click()
        number += 1
    page.screenshot(path="shots/step3_last_page.png")
    browser.close()

with open("prices.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)

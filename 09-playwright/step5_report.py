from playwright.sync_api import sync_playwright


def money(text):
    return float(text.strip("$"))


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(device_scale_factor=2)
    page.goto("http://localhost:8000")
    page.get_by_label("Category").select_option("All")
    page.get_by_label("On sale only").check()
    print("product                now     was  lowest  shop  real  cart")
    for card in page.get_by_role("article").all():
        name = card.get_by_role("heading").inner_text()
        now = money(card.get_by_test_id("price").inner_text())
        was = money(card.get_by_test_id("was").inner_text())
        card.get_by_role("button", name="Details").click()
        dialog = page.get_by_role("dialog")
        history = dialog.get_by_test_id("old-price").all_inner_texts()
        lowest = min(money(t) for t in history[:-2])  # before the sale started
        if now > lowest:
            page.screenshot(path="shots/step5_history.png")
        dialog.get_by_role("button", name="Close").click()
        card.get_by_role("button", name="Add to cart").click()
        cart = page.get_by_role("status").inner_text()
        if cart != "Added to cart":
            page.screenshot(path="shots/step5_cart.png")
        shop, real = now / was - 1, now / lowest - 1
        print(f"{name:18}{now:8.2f}{was:8.2f}{lowest:8.2f}", end="")
        print(f"{shop:6.0%}{real:+6.0%}  {cart}")
    browser.close()

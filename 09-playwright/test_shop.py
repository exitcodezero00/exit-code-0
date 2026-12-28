from playwright.sync_api import Page, expect


def test_sale_filter(page: Page):
    page.goto("/")
    page.get_by_label("On sale only").check()
    expect(page.get_by_role("article")).to_have_count(7)


def test_add_to_cart(page: Page):
    page.goto("/")
    page.get_by_role("button", name="Add to cart").first.click()
    expect(page.get_by_text("Cart: 1")).to_be_visible()
    expect(page.get_by_role("status")).to_have_text("Added to cart")

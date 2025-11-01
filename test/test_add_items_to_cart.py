from playwright.sync_api import Page, expect


# Here in this script I will be adding items to cart using filters.

def test_add_items_to_cart(page: Page):
    """Adding Items To Cart"""
    # I am adding two items to cart and checking all three added or not.
    # Login
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning")
    page.get_by_role("combobox").select_option("teach")
    page.get_by_role("button", name="Sign in").click()
    # Adding Items
    iphone_product = page.locator("app-card").filter(has_text="iphone X")   # Using CSS locator with Tag name
    iphone_product.get_by_role("button", name="Add").click()
    blackberry_product = page.locator("app-card").filter(has_text="Blackberry")
    blackberry_product.get_by_role("button", name="Add").click()
    nokia_product = page.locator("app-card").filter(has_text="Nokia Edge")
    nokia_product.get_by_role("button", name="Add").click()
    # Checking the checkout button count
    page.get_by_text("Checkout").click()    # After adding items this checkout will have count, but it will check with partial text also.
    expect(page.locator(".media-body")).to_have_count(3)    # Putting Assertion on count




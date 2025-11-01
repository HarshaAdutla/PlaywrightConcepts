from playwright.sync_api import Playwright
from utils.api_base import APIOrders

single_order_data = {"orders": [{"country": "India", "productOrderedId": "68a961459320a140fe1ca57a"}]}
login_date = {"userEmail": "tester0507@gmail.com", "userPassword": "Tester@0507"}


# This test case will handle the single order.
def test_e2e_order_and_validation(playwright: Playwright):
    # Order Placing Through API
    api_utils = APIOrders()
    response = api_utils.create_orders(playwright, login_date, single_order_data)

    # UI Verification (In the coming script this will be optimized)
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill("tester0507@gmail.com")
    page.locator("#userPassword").fill("Tester@0507")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="Orders").click()

    order = page.locator("tbody tr:nth-child(1) th").text_content() # This will get us the recent order. Hence, I am hardcoding the locator with index
    assert order == response["orders"][0]
    print(f"One Orders Placed Successfully. Order ID: {order}:")

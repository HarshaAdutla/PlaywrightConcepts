from playwright.sync_api import Playwright, expect


class UIUtils:

    def ui_login(self, playwright: Playwright):
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://rahulshettyacademy.com/client")
        page.get_by_placeholder("email@example.com").fill("tester0507@gmail.com")
        page.locator("#userPassword").fill("Tester@0507")
        page.get_by_role("button", name="Login").click()
        return page

    def ui_order_verification(self, playwright: Playwright, response):
        page = self.ui_login(playwright)
        page.get_by_role("button", name="ORDERS").click()
        if len(response["orders"]) > 1:
            for order in response["orders"]:
                order_row = page.locator("tbody tr").filter(has_text=order)
                order_row.get_by_role("button", name="View").click()
                expect(page.locator(".tagline")).to_have_text("Thank you for Shopping With Us")
                print(f"Orders Placed Successfully. Order ID: {order}")
                page.go_back()
        else:
            order = page.locator("tbody tr:nth-child(1) th").text_content()
            print(f"One Orders Placed Successfully. Order ID: {order}:")
            assert order == response["orders"][0]

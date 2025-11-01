from playwright.sync_api import Page, expect, Playwright


def test_error_validation(page: Page):  # Here page is just the reference for the Page class
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning00")  # This is a Wrong Password
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign in").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()  # This is an Assertion.


# We can put a lot of assertions on lot of conditions. We can check tha in the playwright assertion site in google.


# Now I am running the above same test in firefox.
# To run a test in other browsers other than chromium we need to start from the playwright. We can't use the page directly.
def test_firefox_execution(playwright: Playwright):  # Here playwright is just the reference for the Playwright class
    firefox_browser = playwright.firefox.launch(headless=False)
    context = firefox_browser.new_context()
    page = context.new_page()
    # From Now onwards the test is same. So I am copying and pasting the above very same code. And will execute in firefox.
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning00")  # This is a Wrong Password
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign in").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()    # This is an assertion

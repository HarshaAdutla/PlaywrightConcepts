import time

from playwright.sync_api import Page


def test_first_test(playwright):
    browser_instance = playwright.chromium.launch(headless=False, args=["--start-maximized"])
    context = browser_instance.new_context(viewport=None)
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    time.sleep(2)
    page.close()


def test_second_test(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    time.sleep(4)
    page.close()

# In this script we have seen how to invoke the browser using both fixtures.
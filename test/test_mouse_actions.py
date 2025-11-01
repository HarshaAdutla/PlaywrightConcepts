import time

from playwright.sync_api import Page


# Mouse Hover and Context Click
def test_mouse_actions(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    # Mouse Hover
    page.get_by_role("button", name="Mouse Hover").hover()
    time.sleep(2)
    page.get_by_text("Reload").click()
    time.sleep(2)

    # Context Click
    # page.get_by_role("button", name="Open Window").click(button="right")
    # Commenting this bcz when we give right click it opens the options but don't close it so this will halt the execution.

    time.sleep(2)

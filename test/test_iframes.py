import time

from playwright.sync_api import Page, expect


def test_frames(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    # We have the page_frame id and writing the CSS fot it. But we should not use the page.locator this will search in the parent page.
    # We need to use page_frame locator.
    page_frame = page.frame_locator("#courses-iframe")
    page_frame.get_by_role("link", name="All Access plan").click()
    expect(page_frame.get_by_text("All Access Subscription")).to_be_visible()  # This is inside the page_frame
    # Validating Text in the frame.
    expect(page_frame.locator("body")).to_contain_text("Happy Subscibers!")  # Searching this text in entire frame body.
    time.sleep(2)
    # If i want to access the parent page, I can simply use the page.
    expect(page.get_by_text("Practice Page")).to_be_visible()
    print(page.get_by_text("Practice Page").text_content())

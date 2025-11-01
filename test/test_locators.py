import time

from playwright.sync_api import Page, expect


def test_locators(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    # Label:- We can find an element using its label name.
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning")
    # Role:- get_by_role:- We can get element by its role.
    page.get_by_role("combobox").select_option("teach")  # Here The dropdown role is a combobox because it has multiple options.
    # CSS Locator:- page.locator. We can write css on ID, Class, Tag name.
    page.locator("#terms").check()  # This is an ID turned into CSS using '#'
    page.get_by_role("button", name="Sign in").click()
    time.sleep(4)

    # There is another locator which is get_by_placeholder.
    # We can use the placeholder test as locator too. I am checking it in a different website.

    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()  # First I am Checking whether it is visible or not
    page.get_by_role("button", name="Hide").click()  # Then I am Hiding it by clicking on hide button
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()  # Now I am checking whether it is hidden or not.
    time.sleep(3)

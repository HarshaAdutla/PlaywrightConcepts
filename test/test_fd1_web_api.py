import time

from playwright.sync_api import Playwright

from utils.api_base import APIOrders
from utils.data_extraction import load_test_data

data = load_test_data()


def test_e2e_web_api(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    contex = browser.new_context()
    page = contex.new_page()

    # Creating Order
    api_utils = APIOrders()
    print(f'Token is: {api_utils.get_token(playwright, data["Login data"])}')  # I am just printing the token.
    api_utils.create_orders(playwright, data["Login data"], data["single_order_data"])

    # Login
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill("tester0507@gmail.com")
    page.locator("#userPassword").fill("Tester@0507")
    page.get_by_role("button", name="Login").click()
    time.sleep(2)
    # User logged in, token will be generated.


# I have created one util file for all the api calls and api operations. We can call those methods in this script to perform the test.
# Loging in through  API and extracting token from the response.
# def test_login_api(playwright: Playwright):


# Creating an order through API.
def test_create_oder_api(playwright: Playwright):
    # Creating Order
    api_utils = APIOrders()
    api_utils.create_orders(playwright, data["Login data"], data["single_order_data"])

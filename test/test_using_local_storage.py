from playwright.sync_api import Playwright, expect

from utils.api_base import APIOrders
from utils.data_extraction import load_test_data

# When we log in to website it will create a token for each user and next time when we open that site it will directly logged in because it uses
# that token to log in, so we don't have to enter the credentials each time.
# And each login will take some time. So by using that local storage to log in we can eliminate a lot of time and it will increase the speed of
# test execution.


testing_data = load_test_data()


def test_local_storage(playwright: Playwright):
    api_base = APIOrders()
    get_token = api_base.get_token(playwright, testing_data["Login data"])  # This will log in to the site and will create a token for the user.
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    # Script to inject token to local storage.
    # All the browsers on javaScript, so we need to pass the token in javaScript only.
    # Because any javaScrip initialization has to be wrapped in triple quotes.
    # In javaScript we have some methods like setItem and getItem etc., here are using the setItem because we are setting an item to the local storage

    page.add_init_script(
        f"""localStorage.setItem('token', '{get_token}')""")  # We need to make it an F-string bcz we put the value variable not value
    page.goto("https://rahulshettyacademy.com/client")  # This will ask credentials. So before this step we need to add the token to the local storage
    page.get_by_role("button", name="ORDERS").click()
    expect(page.get_by_text("Your Orders")).to_be_visible()

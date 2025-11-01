import time

from playwright.sync_api import Page

# Here I am going to intercept order api call and will be passing the empty response instead of the original api response.
# When did I intercept the response? when api is hit and response is generated and while it is going to the browser to fulfill the response with
# the fake response that's why we use fulfill method to do this.


fake_payload = {"data": [], "message": "No Orders"}  # This will be displayed for the user who don't have any orders in their account.


def intercept_response(route):
    route.fulfill(
        json=fake_payload
    )


def test_network_interception(page: Page):
    page.goto("https://rahulshettyacademy.com/client")

    # Now I am creating an event watcher/ listener to check if the mentioned url is hit then the provided response will have to go to the UI.
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", intercept_response)
    # Above I have created an event watcher so whenever that mentioned api hits it will run the mentioned function. Yes we need to define that
    # function as a regular function not as a pytest function.
    page.get_by_placeholder("email@example.com").fill("tester0507@gmail.com")
    page.locator("#userPassword").fill("Tester@0507")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="ORDERS").click()
    time.sleep(2)
    text = page.locator(".mt-4").text_content()
    print(text)

import time
from playwright.sync_api import Page


# As we saw in the last script we can also intercept the request also.
# When we click on View button on the orders page we see full details because there is one api which hits with the order ID.
# Technically we can't see other persons orders on out accounts.
# Test Case:- Now if I intercept the request and enter the order id which is placed by someone then what will be the behaviour.
# This is the api which will hit when we click on View button, and it will have the order id as parameter.
# https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=68f8e33bf669d6cb0a24dc56

# If this message "You are not authorized to see this order" appears then the test passed, if the order details displayed then it's a bug.

# When to intercept?, here we are intercepting the request so when the api got hit and before it reaches to the server we need to intercept it. So
# we use continue_() method to this.

# This is same as last script only change is we are intercepting it before it goes to the server, it means after intercepting it has to continue
# the flow that's why we use the continue_() method.


def intercept_request(route):
    """When The mentioned api got hit, then this request will hit instead of that one(with different order ID)"""
    route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=68f91623f669d6cb0a2557d5")


def test_intercept_request(page: Page):
    page.goto("https://rahulshettyacademy.com/client")

    # Now I am creating an event watcher/ listener to check if the mentioned url is hit then the provided request will have hit instead of the
    # original request.
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", intercept_request)
    # Above I have created an event watcher so whenever that mentioned api hits it will run the mentioned function. Yes we need to define that
    # function as a regular function not as a pytest function.
    page.get_by_placeholder("email@example.com").fill("tester0507@gmail.com")
    page.locator("#userPassword").fill("Tester@0507")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button", name="view").first.click()
    # First time i just debugged this test and got the text from the test.
    time.sleep(3)
    info_message = page.locator(".blink_me").text_content()
    print(info_message)

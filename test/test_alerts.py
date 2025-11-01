import time

from playwright.sync_api import Page


def test_alerts_and_popups(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    # We have to create an event watcher before we click on the popup button.
    page.on("dialog", lambda dialog: dialog.accept())  # We use dismiss() also.
    time.sleep(2)  # I put the sleep here just to see the popup because it will execute very fast.
    page.get_by_role("button", name="Confirm").click()  # This will give us the popup

# In above, we have created a listener to accept the alert. In playwright this event will work for all the alerts which are coming in this execution
# So if we want to reject any other alert in the same execution we can't do it.
# We can turn off the events in playwright by giving the name of the function, but here we have defined the lambda function.
# lambda will create an anonymous function with no name so we can not turn this off. To do this instead of using lambda function we need to create
# our own functions.
# Like Below:

# Function to accept alerts.
def alert_accept(dialog):
    dialog.accept()

# Function to reject the alerts.
def alert_reject(dialog):
    dialog.dismiss()


def test_accept_reject_alerts(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.on("dialog", alert_accept) # Accepts the alert and will be on for all the alerts.
    page.get_by_role("button", name="Confirm").click()
    time.sleep(2)
    # Turn off the above listener. We don't have off() function in pythin to turn off the event we can use once() function.
    page.once("dialog", alert_accept)   # This will make the listener active for once only.
    page.get_by_role("button", name="Confirm").click()
    time.sleep(2)

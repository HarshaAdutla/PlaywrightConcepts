from playwright.sync_api import Page


# Here in this script we will be handling the child windows.
# So first I am opening the browser using page class.

# Now my goal is to print the email id mentioned in the new window.
# Before we open the new window we need to create a listener to handle the windows.
def test_child_windows(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    with page.expect_popup() as new_page_info:  # Defining a event watcher/ listener for the child window.
        page.locator(".blinkingText").click()
        child_page = new_page_info.value
        paragraph = child_page.locator(".red").text_content()
        words = paragraph.split("at")
        email = (words[1].strip().split(" ")[0])  # Using strip and split operations to get the email id.
        assert email == "mentor@rahulshettyacademy.com"
    # When we goes out of the with block then the control comes to the parent page.
    print(f'Text In Home Page is: {page.locator(".blinkingText").text_content()}')


"""
In above before hitting the link which opens the new window I have created a event watcher/ listener using ‘with’. It means that we are telling that there will be chance to open a new window when we click on the link and it opens the new window that new window info will be captured in to the new_window_info.

Then I am using the new_window_info value and assigning it to a variable which is ‘child_page’. 

So now the new window is in the child_page we can perform any operation on that page and when we come out of the ‘**with**’ block it will automatically treats it as home page. child window has no life now because we come out of the with block.

I have wrote a print statement out of the with block which means that will search for that element in the home page not in the child window.
"""

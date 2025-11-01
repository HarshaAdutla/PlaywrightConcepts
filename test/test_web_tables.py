from playwright.sync_api import Page, expect


# Task is: check the rice column price is 37.
# Steps To achieve this,(Table is dynamic. Rows and columns might change places)
# 1. Check whether the price column is there or not and if its there get the column index.
# 2. Check whether the rice row is there are not.
# 3. Now we know both row and column index's using them put assertion that the price of rice should be 37.

def test_tables(page: Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    # 1. Check whether the price column is there or not and if its there get the column index.
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count() > 0:
            column_index = index
            break

    # 2. Check whether the rice row is there are not.
    rice_row = page.locator("tr").filter(has_text="Rice")
    print(rice_row.locator("td").nth(column_index).text_content())
    # Putting assertion.
    expect(rice_row.locator("td").nth(column_index)).to_have_text("37")  # I am not checking on the entire table here, just checking on the rice row.

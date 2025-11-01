from utils.api_utils import get_value_from_response
from utils.ui_utils import UIUtils
from utils.api_base import APIOrders
from utils.data_extraction import load_test_data

# Here I am going to place multiple orders and validating them in the UI.
# We can use this very same script to place a single order. Just change the data while passing to the create_orders function.

"""
This data is now defined in the test_data.json file.
login_date = {"userEmail": "tester0507@gmail.com", "userPassword": "Tester@0507"}
single_order_data = {"orders": [{"country": "India", "productOrderedId": "68a961459320a140fe1ca57a"}]}
multi_order_data = {"orders": [{"country": "India", "productOrderedId": "68a961459320a140fe1ca57a"},
                               {"country": "India", "productOrderedId": "68a961719320a140fe1ca57c"}]}
"""
# Reading the Data From JSON
data = load_test_data()


# Placing Orders And Verification
def test_place_and_verify_orders(playwright):
    api_base = APIOrders()
    response = api_base.create_orders(playwright, data["Login data"], data["multi_order_data"])  # Placed multiple orders.
    print(f"JSON Response is: {response}")

    # Validating the multiple order in UI.
    ui_utils = UIUtils()
    ui_utils.ui_order_verification(playwright, response)

    # Verifying the Message inside the Response. I have created a new function in api_utils to fetch values from the response
    info_message = get_value_from_response(response, "message")
    print(f"Message is:- {info_message}")

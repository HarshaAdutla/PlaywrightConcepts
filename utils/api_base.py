from playwright.sync_api import Playwright


class APIOrders:

    def get_token(self, playwright: Playwright, login_data):
        requests = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        login_response = requests.post("/api/ecom/auth/login",
                                       data=login_data,
                                       headers={"content-type": "application/json"})
        assert login_response.ok  # Validate the response code.
        response_body = login_response.json()
        return response_body["token"]

    def create_orders(self, playwright: Playwright, login_credentials, testing_data):
        token = self.get_token(playwright, login_credentials)
        requests = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = requests.post("/api/ecom/order/create-order",
                                 data=testing_data,
                                 headers={"Authorization": token,
                                          "Content-Type": "Application/json"})
        return response.json()

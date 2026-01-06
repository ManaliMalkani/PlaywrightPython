from playwright.sync_api import Playwright

ordersPayload = {
    "orders": [
        {
            "country": "India",
            "productOrderedId": "68a961959320a140fe1ca57e"
        }
    ]
}




class APIUtils:

    def getToken(self, playwright: Playwright,user_credentials):
        userEmail = user_credentials["userEmail"]
        userPassword = user_credentials["userPassword"]
        loginPayload = {
            "userEmail": userEmail,
            "userPassword": userPassword
        }
        api_request_context = playwright.request.new_context(
            base_url="https://rahulshettyacademy.com",
            ignore_https_errors=True
        )
        response = api_request_context.post(
            "api/ecom/auth/login",
            data=loginPayload
        )

        assert response.ok, "Login API failed"

        responseBody = response.json()
        print(responseBody)

        return responseBody["token"]

    def createOrder(self, playwright: Playwright,user_credentials):
        token = self.getToken(playwright,user_credentials)

        api_request_context = playwright.request.new_context(
            base_url="https://rahulshettyacademy.com",
            ignore_https_errors=True
        )
        response = api_request_context.post(
            "/api/ecom/order/create-order",
            data=ordersPayload,
            headers={
                "Content-Type": "application/json",
                "Authorization": token
            }
        )

        print(response.json())
        response_body = response.json()
        return response_body["orders"][0]

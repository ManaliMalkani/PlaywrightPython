import playwright

from playwright.sync_api import Page, Playwright, expect
from utils.apiBase import APIUtils

fakePayloadOrderResponse = {"data":[],"message":"No Orders"}
def intercept_response(route):
    route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=6711e249ae2afd")

def test_Network1(page: Page):
    page.goto("https://rahulshettyacademy.com/client")
    # page.route("https://rahulshettyacademy.com/api/ecom/product/get-all-products")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", intercept_response)
    page.get_by_placeholder("email@example.com").fill("manali@test.com")
    page.get_by_placeholder("enter your passsword").fill("Test@1234")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button", name="View").first.click()
    message = page.locator(".blink_me").text_content()
    print(message)

def test_session_storage(playwright: Playwright):
    api_utils = APIUtils()
    token = api_utils.getToken(playwright,user_credentials)   # Now token is a string, not dict

    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # Inject valid JWT token before navigating
    page.add_init_script(f""" 
        window.localStorage.setItem('token', '{token}');
    """)

    page.goto("https://rahulshettyacademy.com/client")

    # Wait for the dashboard to load fully
    page.wait_for_selector("button[routerlink*='dashboard/myorders']")

    # Click on ORDERS
    page.get_by_role("button", name="ORDERS").click()

    # Assertion
    expect(page.get_by_text('Your Orders')).to_be_visible()
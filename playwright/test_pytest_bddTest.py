import pytest
from pytest_bdd import given, when, then, parsers, scenarios

from pageObjects.login import LoginPage
from utils.apiBase import APIUtils

# Load all scenarios from feature file
scenarios('../features/orderTransaction.feature')


# -------------------------
# Shared data fixture
# -------------------------
@pytest.fixture
def shared_data():
    return {}


# -------------------------
# GIVEN STEPS
# -------------------------
@given(parsers.parse('place the item order with {username} and {password}'))
def place_item_order(playwright, username, password, shared_data, user_credentials):
    """
    Creates an order via API and stores orderId for UI validation
    """
    # Prepare credentials
    user_credentials['userEmail'] = username
    user_credentials['userPassword'] = password

    # Create order via API
    api_utils = APIUtils()
    order_id = api_utils.createOrder(playwright, user_credentials)

    # Store orderId for later steps
    shared_data['orderId'] = order_id


@given('user is on landing page')
def user_is_on_landing_page(browserInstance, shared_data):
    login_page = LoginPage(browserInstance)
    login_page.navigate()

    shared_data['loginPage'] = login_page


# -------------------------
# WHEN STEPS
# -------------------------
@when(parsers.parse('I log in to portal with {username} and {password}'))
def user_logs_in(browserInstance, username, password, shared_data):
    login_page = shared_data['loginPage']
    dashboard_page = login_page.login(username, password)

    shared_data['dashboardPage'] = dashboard_page


@when('navigate to orders page')
def navigate_to_orders_page(shared_data):
    dashboard_page = shared_data['dashboardPage']
    order_history_page = dashboard_page.selectOrdersNavLink()

    shared_data['orderHistoryPage'] = order_history_page


@when('select the orderId')
def select_order_id(shared_data):
    order_history_page = shared_data['orderHistoryPage']
    order_id = shared_data['orderId']

    order_details_page = order_history_page.selectOrder(order_id)
    shared_data['orderDetailsPage'] = order_details_page


# -------------------------
# THEN STEP
# -------------------------
@then('order message is successfully displayed')
def verify_order_success_message(shared_data):
    order_details_page = shared_data['orderDetailsPage']
    order_details_page.verifyOrderMessage()

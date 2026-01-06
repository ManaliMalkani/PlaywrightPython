import pytest
from playwright.sync_api import Playwright, sync_playwright


# -------------------------
# Pytest CLI option
# -------------------------
def pytest_addoption(parser):
    parser.addoption(
        "--browser_name",
        action="store",
        default="chrome",
        help="Browser selection: chrome or firefox"
    )


# -------------------------
# Playwright session
# -------------------------
@pytest.fixture(scope="session")
def playwright():
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope="session")
#def user_credentials(request):
    #return request.param

def user_credentials():
    """
    Shared mutable dict for API + UI steps
    """
    return {}

# -------------------------
# Browser / Page fixture
# -------------------------
@pytest.fixture
def browserInstance(playwright, request):
    browser_name = request.config.getoption("--browser_name")

    if browser_name == "chrome":
        browser = playwright.chromium.launch(headless=False)
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False)
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    context = browser.new_context()
    page = context.new_page()

    yield page

    context.close()
    browser.close()


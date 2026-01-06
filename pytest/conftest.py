import pytest

@pytest.fixture(scope="session")
#@pytest.fixture(scope="function")
def preSetupWork():
    print("I setup browser instance")

@pytest.fixture(scope="function")
def pre_eachTest():
    print("I setup every test instance")
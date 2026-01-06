#Fixtures
import pytest


#@pytest.fixture
#def pre_work():
    #print("I setup browser instance")
#@pytest.fixture(scope="class")
@pytest.fixture(scope="module")
def pre_work():
    print("I setup module instance")
    return "pass"

@pytest.fixture(scope="function")
def second_work():
    print("I setup second work instance")
    yield
    print("I teardown second work instance")

@pytest.mark.smoke
def test_initialCheck(pre_work,pre_eachTest,second_work):
    print("Testing initialCheck")
    assert pre_work == "pass"

@pytest.mark.skip
def test_SecondCheck(preSetupWork,pre_eachTest,second_work):
    print("Testing SecondCheck")

import json

import pytest


@pytest.fixture(scope="session")
def user_credentials(request):
    return request.param


# @pytest.fixture(params= load_test_data())
# def test_data(request):
#     return request.param

@pytest.fixture(scope="function")
def load_test_data():
    with open("//Users/harsha/PycharmProjects/Playwright/data/test_data.json") as f:
        test_data = json.load(f)
        return test_data


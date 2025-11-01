import json

def load_test_data():
    with open("//Users/harsha/PycharmProjects/Playwright/data/test_data.json") as f:
        test_data = json.load(f)
        return test_data

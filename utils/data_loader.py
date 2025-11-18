import json
import os
import allure
import pytest


test_file_path = "test_data/test_data.json"

def get_project_root() -> str:
    """Return the absolute path to the project root directory."""
    return os.path.abspath(os.path.dirname(os.path.dirname(__file__)))

@allure.step("Load JSON test data from file: {filepath}")
def load_json_data(filepath: str) -> dict:
    """
    Load JSON data safely from a file relative to the project root.
    Raises descriptive errors if a file or key is missing.
    """
    file_path = os.path.join(get_project_root(), filepath)
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Test data file not found: {file_path}")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in {file_path}: {e}")


def get_data():

    with allure.step("Load all test data from JSON files"):
        data = {
            "data": load_json_data(test_file_path)
        }
    return data

@pytest.fixture
def group_data():
    """Provide only group data from preloaded JSON."""
    data = get_data()
    return data["data"]["groups"]

@pytest.fixture
def constant_cal_data():
    """Provide only constant data from preloaded JSON."""
    data = get_data()
    return data["data"]["constant_calculation"]



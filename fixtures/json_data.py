import pytest

from utils.data_helpers import load_json_data


@pytest.fixture(scope="session")
def group_data():
    data = load_json_data('test_data/user_data.json')
    return data["groups"]



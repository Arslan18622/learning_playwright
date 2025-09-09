import json
import pytest
from pathlib import Path

@pytest.fixture(scope="session")
def test_data():
    """Fixture to load test data from JSON file once per test session."""
    data_file = Path(__file__).parent / "user_data.json"
    with data_file.open(encoding="utf-8") as f:
        data = json.load(f)
    return data["groups"]["create_group"]

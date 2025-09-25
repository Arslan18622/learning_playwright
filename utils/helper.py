import pytest

from conftest import test_statuses


def skip_if_scenario_failed(scenario_nodeid):
    """
    Helper to be called in step to skip test if prerequisite scenario failed.
    """
    status = test_statuses.get(scenario_nodeid)
    if status is True:
        pytest.skip(f"Skipped because prerequisite scenario '{scenario_nodeid}' failed")
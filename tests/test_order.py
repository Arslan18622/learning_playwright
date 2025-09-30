import pytest

# Map test nodeids or partial identifiers to execution order (lower runs first)
ORDER_MAP = {
    "tests/test_login.py::test_successful_login": 1,
    "tests/test_groups.py::test_sorting_the_group_list": 2,
    "tests/test_groups.py::test_successful_create_group": 4,
    "tests/test_groups.py::test_search_for_created_group": 3,
    "tests/test_groups.py::test_Delete_the_created_group": 50,

}

# def pytest_collection_modifyitems(session, config, items):
#     # Sort tests according to the ORDER_MAP keys and values
#     def get_order(item):
#         for key, order in ORDER_MAP.items():
#             if key in item.nodeid:
#                 return order
#         return 1000  # Default order for tests not listed
#
#     items.sort(key=get_order)
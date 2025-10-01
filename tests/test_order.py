import pytest

# Map test nodeids or partial identifiers to execution order (lower runs first)
ORDER_MAP = {
    "tests/test_login.py::test_successful_login": 1,
    "tests/test_groups.py::test_sorting_the_group_list": 2,
    "tests/test_groups.py::test_search_for_created_group": 3,
    "tests/test_groups.py::test_successful_create_group": 4,
    "tests/test_groups.py::test_edit_the_created_group": 5,
    "tests/test_groups.py::test_Delete_the_created_group": 50,

}
import pytest

# Map test nodeids or partial identifiers to execution order (lower runs first)
ORDER_MAP = {
    "tests/test_login.py::test_successful_login": 1,
    "tests/test_groups.py::test_verify_ascending_order": 2,
    "tests/test_groups.py::test_verify_descending_order": 3,
    "tests/test_groups.py::test_search_for_created_group": 4,
    "tests/test_groups.py::test_successful_create_group": 5,
    "tests/test_groups.py::test_edit_the_created_group": 6,
    "tests/test_constant-calculation.py::test_Successful_create_constant": 7,
    "tests/test_constant-calculation.py::test_Successful_create_calculation": 8,
    "tests/test_groups.py::test_Delete_the_created_group": 9
}



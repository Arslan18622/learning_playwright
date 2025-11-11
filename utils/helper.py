import re
import pytest

from pyuca import Collator




def skip_if_scenario_failed(scenario_nodeid):
    """
    Helper to be called in step to skip test if prerequisite scenario failed.
    """
    from conftest import test_statuses

    status = test_statuses.get(scenario_nodeid)
    if status is True:
        pytest.skip(f"Skipped because prerequisite scenario '{scenario_nodeid}' failed")

'''Sorting methods based on different approaches'''
# 1 - Normalize by removing spaces
# def sorted_list(raw_list, order_type):
#     if order_type == 'asc':
#         return sorted(raw_list, key=lambda s: s.lower().replace(" ", ""))
#     else:
#         return sorted(raw_list, key=lambda s: s.lower().replace(" ", ""), reverse=True)

# 2 - Normalize more fully (remove punctuation and fold case).
# This is safer than blind .replace(" ", "") if there may be other punctuation differences.
# def normalize(s):
#     s = unicodedata.normalize("NFKD", s).casefold()
#     s = re.sub(r"\s+", "", s)               # remove whitespace
#     s = re.sub(r"[^\w]", "", s, flags=re.UNICODE)  # remove punctuation
#     return s
#
# def sorted_list(raw_list, order_type):
#     if order_type == 'asc':
#         return sorted(raw_list, key=normalize)
#     else:
#         return sorted(raw_list, key=normalize)

# 3 - Proper locale-sensitive collation — use a UCA collator (best if you need exact localeCompare semantics)
# # Use pyuca or PyICU to apply Unicode Collation Algorithm in Python:
# pip install pyuca
def normalize(s: str):
    return re.sub(r"\s+", "", s.lower())  # remove spaces before sorting

def sorted_list(raw_list, order_type):
    c = Collator()
    """Return sorted list in given order_type ('asc' or 'desc').
           Fail test if order_type is invalid.
        """
    if order_type not in ("asc", "desc"):
        pytest.fail(f"Invalid order_type '{order_type}'. Expected 'asc' or 'desc'.", pytrace=False)

    reverse = order_type == "desc"
    return sorted(raw_list, key=lambda s: c.sort_key(normalize(s)), reverse=reverse)

def get_list(ele):
    data_list = [item.inner_text().strip().lower() for item in ele.all()]
    return data_list
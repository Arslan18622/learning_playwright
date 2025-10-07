from pickle import FALSE

import allure
import pytest

from tests.test_order import ORDER_MAP
from utils.data_helpers import get_cwd
from utils.env_helpers import get_base_url, get_env, get_user_name, get_password

def pytest_addoption(parser):
    parser.addoption("--env", action="store", default="test", choices=["test", "stag", "prod"], help="Environment: test, stag, prod")


@pytest.fixture(scope="session")
def env(request):
    return get_env(request)

@pytest.fixture(scope="session")
def base_url(env):
    return get_base_url(env)

@pytest.fixture(scope="session")
def user_name(env):
    return get_user_name(env)

@pytest.fixture(scope="session")
def password(env):
    return get_password(env)

'''Fixture to get the current working directory, if required'''
@pytest.fixture(scope="session")
def get_working_dir():
    return get_cwd()

'''Hook to set the test order defined in test_order.py file'''
def pytest_collection_modifyitems(session, config, items):
    # Sort tests according to the ORDER_MAP keys and values
    def get_order(item):
        for key, order in ORDER_MAP.items():
            if key in item.nodeid:
                return order
        return 1000  # Default order for tests not listed

    items.sort(key=get_order)

# @pytest.hookimpl(tryfirst=True)
# def pytest_collection_modifyitems(items):
#     for item in items:
#         markers = getattr(item.function, "pytestmark", [])
#
#         # Collect dependency providers and consumers
#         for mark in list(markers):  # copy to avoid modifying while iterating
#             if mark.name.startswith("depends="):
#                 dep = mark.name.split("=", 1)[1]
#
#                 # Remove the raw marker so pytest won't validate it
#                 item.own_markers.remove(mark)
#
#                 # Add dependency marker instead
#                 item.add_marker(pytest.mark.dependency(depends=[dep]))
#
#             else:
#                 # This tag can act as a dependency provider
#                 item.add_marker(pytest.mark.dependency(name=mark.name))


'''Maximize the browser'''
@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    context_args = {**browser_context_args, "viewport": {"width": 1920, "height": 950}}
    return context_args

# def browser_context_args(browser_context_args):
#     # Get the primary monitor's resolution
#     monitor = get_monitors()[0]
#     width, height = monitor.width, monitor.height
#
#     context_args = {**browser_context_args, "viewport": {"width": width, "height": height}}
#     return context_args

@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "args": ["--window-position=0,0"],   # set browser window position
    }

'''
Saving images in case of failure and then attaching with allure
Key Differences:
Method                      File Created     Cleanup Required     Performance
allure.attach.file()            Yes             Manual              Slower
allure.attach() with bytes      No              Automatic           Faster
'''

# Global dictionary to hold test outcomes keyed by test nodeid (optional)
test_statuses = {}


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item,call):
    """
    Hook runs around each test phase (setup, call, teardown).
    We focus on the 'call' phase which is the actual test function execution.
    """
    print(f"[Hook] Before {call.when} phase for {item.nodeid}")
    # Let pytest run the test phase and other hooks first
    outcome = yield
    rep = outcome.get_result()
    print(f"[Hook] After {rep.when} phase for {item.nodeid} - Passed: {rep.passed}")
    # Attach this TestReport to the test item object for later reference
    setattr(item, f"rep_{rep.when}", rep)

    # Store pass/fail status for the test call phase in global dict
    if rep.when == "call":
        test_statuses[item.nodeid] = rep.failed


@pytest.fixture
def context(context, request):
    """
    Playwright 'context' fixture wrapper for test.

    Before yield: test runs.
    After yield: fixture teardown, capture screenshot on failure and attach to allure.
    """
    print("[Fixture] Setup (before yield)")

    # Yield to execute the test function using this 'context'
    yield context

    print("[Fixture] Teardown (after yield) - Checking test result")

    # After test finished execution, check if test failed
    rep_call = getattr(request.node, "rep_call", None)
    if rep_call and rep_call.failed and context.pages:
        try:
            # Capture full page screenshot from Playwright page
            page = context.pages[0]
            png_bytes = page.screenshot(full_page=True)

            # Attach screenshot to allure report
            allure.attach(
                png_bytes,
                name=f"{request.node.name}.png",
                attachment_type=allure.attachment_type.PNG,
            )
        except Exception as error:
            # Attach error details if screenshot capturing failed
            allure.attach(
                f"Unable to take screenshot: {str(error)}",
                name="screenshot_error.txt",
                attachment_type=allure.attachment_type.TEXT,
            )
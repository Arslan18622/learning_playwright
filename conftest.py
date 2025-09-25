from pickle import FALSE

import allure
import pytest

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

# Global dictionary to hold test outcomes keyed by test nodeid
test_statuses = {}

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item,call):

    outcome = yield

    if call.when == "teardown":
        print(f"\nEnd Test in teardown: {item.nodeid}")

    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

    # Store the pass/fail status for the call phase
    if rep.when == "call":
        test_statuses[item.nodeid] = rep.failed



@pytest.fixture
def context(context, request):
    if request.node.rep_setup:
        print(f"\nStart Test in call: {request.node.name}")
    yield context  # Pause here: test runs now

    # Capture artifacts on failure
    if hasattr(request.node, 'rep_call') and request.node.rep_call.failed:
        try:
            page = context.pages[0]
            png_bytes = page.screenshot(full_page=True)
            allure.attach(
                png_bytes,
                name=f"{request.node.name}.png",
                attachment_type=allure.attachment_type.PNG,
            )
        except Exception as error:
            # Attach error message if screenshot fails
            allure.attach(
                f"Unable to take screenshot: {str(error)}",
                name="screenshot_error.txt",
                attachment_type=allure.attachment_type.TEXT
            )



#-------------------------------------------------------------------------
# # Global dictionary to hold test outcomes keyed by test nodeid
# test_statuses = {}
#
# @pytest.hookimpl(tryfirst=True, hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     # Run all other hooks to get the test report object first
#     outcome = yield
#     rep = outcome.get_result()
#
#     # Store the pass/fail status for the call phase
#     if rep.when == "call":
#         test_statuses[item.nodeid] = rep.passed
#
#     # If test failed, capture screenshot and attach to allure
#     if rep.when == "call" and rep.failed:
#         context = item.funcargs.get("context", None)  # assuming 'context' fixture used for Playwright
#         if context and context.pages:
#             try:
#                 page = context.pages[0]
#                 png_bytes = page.screenshot(full_page=True)
#                 allure.attach(
#                     png_bytes,
#                     name=f"{item.name}.png",
#                     attachment_type=allure.attachment_type.PNG,
#                 )
#             except Exception as error:
#                 allure.attach(
#                     f"Unable to take screenshot: {str(error)}",
#                     name="screenshot_error.txt",
#                     attachment_type=allure.attachment_type.TEXT
#                 )
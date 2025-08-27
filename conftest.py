import configparser
import os
import re
import allure
import pytest

from pathlib import Path
from utils.env_loader import get_credentials, get_base_url, get_env

def pytest_addoption(parser):
    parser.addoption("--env", action="store", default="test", choices=["test", "stag", "prod"], help="Environment: test, stag, prod")


@pytest.fixture(scope="session")
def env(request):
    return get_env(request)

@pytest.fixture(scope="session")
def base_url(env):
    return get_base_url(env)

@pytest.fixture(scope="session")
def credentials(env):
    return get_credentials(env)


'''Maximize the browser'''
# @pytest.fixture(scope="session")
# def browser_type_launch_args(browser_type_launch_args):
#     """Add maximize arguments for Chromium-based browsers"""
#     launch_args = {**browser_type_launch_args}
#
#     # Add maximize and other useful arguments
#     if "args" not in launch_args:
#         launch_args["args"] = []
#
#     launch_args["args"].extend([
#         "--start-maximized"
#     ])
#     return launch_args
#
#
# @pytest.fixture(scope="session")
# def browser_context_args(browser_context_args, browser_name):
#     """Set context arguments based on browser type"""
#     context_args = {**browser_context_args}
#
#     if browser_name in ['chromium', 'chrome', 'msedge']:
#         # Allow Chromium browsers to maximize naturally
#         context_args["no_viewport"] = True
#     else:
#         # For Firefox/WebKit, use large viewport (they don't support --start-maximized)
#         context_args["viewport"] = {"width": 1920, "height": 1080}
#
#     return context_args

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    context_args = {**browser_context_args}
    context_args["viewport"] = {"width": 1920, "height": 1080}
    return context_args

'''
Saving images in case of failure and then attaching with allure
Key Differences:
Method                      File Created     Cleanup Required     Performance
allure.attach.file()            Yes             Manual              Slower
allure.attach() with bytes      No              Automatic           Faster
'''
@pytest.fixture
def context(context, request):
    yield context # Run test first

    # Capture artifacts on failure
    if hasattr(request.node, 'rep_call') and request.node.rep_call.failed:
        try:
            page = context.pages[0]
            # file_path=f"screenshots/{request.node.name}.png"
            # page.screenshot(path=file_path, full_page=True)
            # allure.attach.file(
            #     str(file_path),
            #     name=f"{request.node.name}.png",
            #     attachment_type=allure.attachment_type.PNG,
            # )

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


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
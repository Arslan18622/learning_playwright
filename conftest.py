import allure
import pytest
from screeninfo import get_monitors
from utils.env_loader import get_base_url, get_env, get_user_name, get_password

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


'''Maximize the browser'''
@pytest.fixture(scope="session")
def browser_type_launch_args():
    return {
        "headless": False,
        "args": ["--window-position=0,0"]
    }



@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    context_args = {**browser_context_args, "viewport": {"width": 1440, "height": 911}}
    return context_args



# def browser_context_args(browser_context_args):
#     # Get the primary monitor's resolution
#     monitor = get_monitors()[0]
#     width, height = monitor.width, monitor.height
#
#     context_args = {**browser_context_args, "viewport": {"width": width, "height": height}}
#     return context_args
#
# @pytest.fixture(scope="session")
# def browser_type_launch_args(browser_type_launch_args):
#     return {
#         **browser_type_launch_args,
#         "args": ["--window-position=0,0"],   # set browser window position
#     }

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

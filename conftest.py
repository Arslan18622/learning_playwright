import os
from pathlib import Path
import pytest
import allure
from pages.page_objects import Pages
from tests.test_order import ORDER_MAP
from utils.env_loader import load_config
from setup.session_setup import once_login, cleanup_auth_file
from teardown.session_teardown import capture_failure_artifacts, manage_videos

test_statuses = {}
VIDEO_DIR = Path("videos")
VIDEO_DIR.mkdir(exist_ok=True)


# -------------------------------------------------
# CLI OPTIONS
# -------------------------------------------------
def pytest_addoption(parser):
    parser.addoption(
        "--env", action="store", default="test", choices=["test", "stag", "prod"],
        help="Environment: test, stag, prod"
    )

# -------------------------------------------------
# CONFIG FIXTURE
# -------------------------------------------------
@pytest.fixture(scope="session")
def config(request):
    return load_config(request)


# -------------------------------------------------
# TEST ORDER FIXTURE
# -------------------------------------------------
def pytest_collection_modifyitems(session, config, items):
    from tests.test_order import ORDER_MAP

    def get_order(item):
        for key, order in ORDER_MAP.items():
            if key in item.nodeid:
                return order
        return 1000
    items.sort(key=get_order)


# -------------------------------------------------
# BROWSER SETTINGS
# -------------------------------------------------
@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {"viewport":{"width": 1920, "height": 950}}


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {**browser_type_launch_args, "args": ["--window-position=0,0"]}


# -------------------------------------------------
# ONE-TIME LOGIN FIXTURE
# -------------------------------------------------
@pytest.fixture(scope="session")
def authenticated_state(browser, config, browser_context_args):
    """Run login once per session."""
    return once_login(browser, config, browser_context_args)


# -------------------------------------------------
# MAIN PAGE FIXTURE
# -------------------------------------------------
@pytest.fixture(scope="function")
def pages(browser, authenticated_state, request, browser_context_args):
    """Per-test page fixture with teardown."""
    context = browser.new_context(
        storage_state=authenticated_state,
        record_video_dir="videos",
        **browser_context_args,

    )
    page = context.new_page()
    pages = Pages(page)
    yield pages

    failed = hasattr(request.node, "rep_call") and request.node.rep_call.failed
    capture_failure_artifacts(page, request, failed)
    manage_videos(page, context, failed)


# -------------------------------------------------
# CLEANUP AFTER SESSION
# -------------------------------------------------
@pytest.fixture(scope="session", autouse=True)
def cleanup():
    yield
    cleanup_auth_file()

# -------------------------------------------------
# TEST HOOK FOR REPORTING
# -------------------------------------------------
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
    if rep.when == "call":
        test_statuses[item.nodeid] = rep.failed

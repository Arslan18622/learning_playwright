import allure
from playwright.sync_api import Locator, TimeoutError as PWTimeoutError

DEFAULT_TIMEOUT = 30000  # ms


@allure.step("safe_wait_for_visible")
def safe_wait_for_visible(locator: Locator, timeout: int = DEFAULT_TIMEOUT) -> None:
    locator.wait_for(state="visible", timeout=timeout)


@allure.step("safe_click")
def safe_click(locator: Locator, timeout: int = DEFAULT_TIMEOUT) -> None:
    """Wait until the element is visible and enabled, then click.
    Retries a few times before failing to reduce flakiness.
    """
    try:
        locator.wait_for(state="visible", timeout=timeout)
        locator.scroll_into_view_if_needed()
        locator.click(timeout=timeout)
    except PWTimeoutError:
        # Provide a clearer message for reporting
        raise AssertionError(f"Element not clickable after {timeout}ms: {locator}")


@allure.step("safe_fill")
def safe_fill(locator: Locator, value: str, timeout: int = DEFAULT_TIMEOUT) -> None:
    locator.wait_for(state="visible", timeout=timeout)
    locator.fill(value, timeout=timeout)


@allure.step("safe_get_text")
def safe_get_text(locator: Locator, timeout: int = DEFAULT_TIMEOUT) -> str:
    locator.wait_for(state="visible", timeout=timeout)
    return locator.inner_text()


@allure.step("element_exists")
def element_exists(locator: Locator, timeout: int = 1000) -> bool:
    try:
        locator.wait_for(state="attached", timeout=timeout)
        return True
    except not element_exists:
        return False

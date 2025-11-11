import os
from pathlib import Path
from pages.page_objects import Pages

AUTH_FILE = Path("auth_state.json")


def once_login(browser, config, browser_context_args):
    """Perform one-time login and save auth state."""
    if AUTH_FILE.exists():
        print("[Auth] Using existing auth state.")
        return AUTH_FILE

    print("[Auth] Performing one-time login...")
    context = browser.new_context(**browser_context_args)
    page = context.new_page()

    pages = Pages(page)
    pages.login.navigate(config.base_url)
    pages.login.login(config.base_url, config.username, config.password)

    page.wait_for_load_state("networkidle")
    context.storage_state(path=AUTH_FILE)
    context.close()

    print("[Auth] Saved new auth state.")
    return AUTH_FILE


def cleanup_auth_file():
    """Delete auth state file after test session ends."""
    if AUTH_FILE.exists():
        try:
            os.remove(AUTH_FILE)
            print("[Auth] Deleted auth state after suite.")
        except Exception as e:
            print(f"[Auth] Cleanup failed: {e}")

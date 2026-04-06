"""
Ever Traduora - Page Object Model
Base Page: Common functionality for all page objects

Page objects contain only locators and actions.
Tests use Playwright's built-in `expect` for assertions.
"""
import logging
import os
import time
from typing import Optional
from playwright.sync_api import Page, Locator


class BasePage:
    """Base page class with common functionality"""

    def __init__(self, page: Page, base_url: str = ""):
        self.page = page
        self.base_url = base_url.rstrip("/")

    # === Navigation ===
    def navigate_to(self, path: str, wait_until: str = "networkidle", timeout: int = 30000):
        """Navigate to a URL path"""
        url = f"{self.base_url}{path}" if path.startswith("/") else f"{self.base_url}/{path}"
        self.page.goto(url, wait_until=wait_until, timeout=timeout)

    # === Element Interactions ===
    def click(self, selector: str, timeout: int = 10000):
        """Click an element"""
        self.page.click(selector, timeout=timeout)

    def click_text(self, text: str):
        """Click element by text content"""
        self.page.click(f'text="{text}"')

    def fill(self, selector: str, text: str):
        """Fill input field"""
        self.page.fill(selector, text)

    def fill_and_wait(self, selector: str, text: str):
        """Fill input and wait briefly for UI update"""
        self.fill(selector, text)
        time.sleep(0.5)

    def get_text(self, selector: str) -> str:
        """Get text content of element"""
        return self.page.text_content(selector)

    def get_attribute(self, selector: str, attribute: str) -> Optional[str]:
        """Get attribute value of element"""
        return self.page.get_attribute(selector, attribute)

    # === Wait Helpers ===
    def wait_for_selector(self, selector: str, timeout: int = 10000, state: str = "visible"):
        """Wait for element to appear"""
        self.page.wait_for_selector(selector, timeout=timeout, state=state)

    def wait_for_url(self, url: str, timeout: int = 10000):
        """Wait for specific URL"""
        self.page.wait_for_url(url, timeout=timeout)

    def wait_for_response(self, url_or_predicate: str, timeout: int = 10000):
        """Wait for network response"""
        with self.page.expect_response(url_or_predicate, timeout=timeout) as response_info:
            pass
        return response_info.value

    # === Screenshot ===
    def take_screenshot(self, name: str, full_page: bool = True) -> str:
        """Take full page screenshot"""
        screenshots_dir = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "screenshots"
        )
        os.makedirs(screenshots_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshots_dir, f"{name}.png")
        self.page.screenshot(path=screenshot_path, full_page=full_page)
        logging.getLogger(__name__).debug(f"Screenshot saved: {screenshot_path}")
        return screenshot_path

    # === Page Title ===
    @property
    def title(self) -> str:
        """Get page title"""
        return self.page.title()

    @property
    def url(self) -> str:
        """Get current URL"""
        return self.page.url

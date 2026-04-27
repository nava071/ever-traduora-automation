"""
Ever Traduora - Test Helpers
Updated to work with Page Object Model.
Utility functions that are not specific to any page.
"""
import os
from playwright.sync_api import Page


def capture_screenshot(page: Page, name: str, description: str = "") -> str:
    """Capture a full page screenshot"""
    screenshots_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "screenshots")
    os.makedirs(screenshots_dir, exist_ok=True)
    screenshot_path = os.path.join(screenshots_dir, f"{name}.png")
    page.screenshot(path=screenshot_path, full_page=True)
    print(f"Screenshot saved: {screenshot_path}")
    return screenshot_path





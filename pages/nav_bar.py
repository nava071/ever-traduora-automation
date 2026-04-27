"""
Ever Traduora - Page Object Model
Nav Bar: Shared navigation bar component
"""
from playwright.sync_api import Page
from pages.base_page import BasePage


class NavBar(BasePage):
    """Page object for the shared navigation bar"""

    # === Locators (Single Source of Truth) ===
    LOCATORS = {
        "user_menu_button": 'button:has-text("account_circle")',
        "account_settings_menu": 'button:has-text("Account Settings")',
        "logout_menu": 'button:has-text("Logout")',
    }

    def __init__(self, page: Page, base_url: str = ""):
        super().__init__(page, base_url)
        self.user_menu_button = self.page.locator(self.LOCATORS["user_menu_button"])
        self.account_settings_menu = self.page.locator(self.LOCATORS["account_settings_menu"])
        self.logout_menu = self.page.locator(self.LOCATORS["logout_menu"])

    # === Actions ===
    def open_user_menu(self):
        """Open the user menu"""
        self.click(self.LOCATORS["user_menu_button"])

    def go_to_account_settings(self):
        """Navigate to Account Settings from user menu"""
        # Hover over user menu button to trigger menu opening
        self.page.locator(self.LOCATORS["user_menu_button"]).first.hover()
        # Wait for menu items to appear
        self.page.wait_for_timeout(1000)
        # Click Account Settings
        self.page.get_by_role("button", name="Account Settings").click()
        self.page.wait_for_load_state("networkidle", timeout=30000)

    def logout(self):
        """Logout from the application"""
        self.open_user_menu()
        self.click(self.LOCATORS["logout_menu"])
        self.page.wait_for_load_state("networkidle", timeout=30000)

    # === State Checks ===
    def expect_user_menu_visible(self, timeout: int = 10000):
        """Verify user menu button is visible"""
        self.expect_visible(self.LOCATORS["user_menu_button"], timeout)

    def expect_logout_option_visible(self, timeout: int = 10000):
        """Verify logout option is visible (menu must be open)"""
        self.expect_visible(self.LOCATORS["logout_menu"], timeout)

    def expect_account_settings_option_visible(self, timeout: int = 10000):
        """Verify account settings option is visible (menu must be open)"""
        self.expect_visible(self.LOCATORS["account_settings_menu"], timeout)
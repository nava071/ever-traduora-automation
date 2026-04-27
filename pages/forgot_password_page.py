"""
Ever Traduora - Page Object Model
Forgot Password Page: Forgot password page elements and actions
"""
from playwright.sync_api import Page
from pages.base_page import BasePage


class ForgotPasswordPage(BasePage):
    """Page object for the Forgot Password page"""

    # === Locators (Single Source of Truth) ===
    LOCATORS = {
        "email_input": 'input[type="email"]',
        "submit_button": 'button[type="submit"]',
        "sign_in_link": 'a:has-text("Sign in")',
    }

    # === Page URLs ===
    URL = "/forgot-password"

    def __init__(self, page: Page, base_url: str = ""):
        super().__init__(page, base_url)
        # Pre-resolve locators for convenience
        self.email_input = self.page.locator(self.LOCATORS["email_input"])
        self.submit_button = self.page.locator(self.LOCATORS["submit_button"])

    # === Navigation ===
    def goto(self):
        """Navigate to forgot password page"""
        self.navigate_to(self.URL)

    # === Actions ===
    def enter_email(self, email: str):
        """Enter email for password reset"""
        self.fill(self.LOCATORS["email_input"], email)

    def submit_reset_request(self):
        """Click the submit button to request password reset"""
        self.click(self.LOCATORS["submit_button"])

    def submit_reset_email(self, email: str):
        """Complete forgot password flow"""
        self.goto()
        self.enter_email(email)
        self.submit_reset_request()
        self.page.wait_for_load_state("networkidle", timeout=30000)

    def click_sign_in_link(self):
        """Navigate to Sign In page"""
        self.click(self.LOCATORS["sign_in_link"])

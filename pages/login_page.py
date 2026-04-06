"""
Ever Traduora - Page Object Model
Login Page: Login page elements and actions
"""
from playwright.sync_api import Page
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page object for the Login page"""

    # === Locators (Single Source of Truth) ===
    LOCATORS = {
        "email_input": 'input[type="email"]',
        "password_input": 'input[type="password"]',
        "submit_button": 'button:has-text("Sign in")',
        "sign_up_link": 'a:has-text("Sign up")',
        "forgot_password_link": 'a:has-text("Forgot")',
        "sign_in_button": 'button:has-text("Sign in")',
    }

    # === Page URLs ===
    URL = "/login"

    def __init__(self, page: Page, base_url: str = ""):
        super().__init__(page, base_url)
        # Pre-resolve locators for convenience
        self.email_input = self.page.locator(self.LOCATORS["email_input"])
        self.password_input = self.page.locator(self.LOCATORS["password_input"])
        self.submit_button = self.page.locator(self.LOCATORS["submit_button"])
        self.sign_up_link = self.page.locator(self.LOCATORS["sign_up_link"])
        self.forgot_password_link = self.page.locator(self.LOCATORS["forgot_password_link"])

    # === Navigation ===
    def goto(self):
        """Navigate to login page"""
        self.navigate_to(self.URL)

    # === Actions ===
    def enter_email(self, email: str):
        """Enter email in the email field"""
        self.fill(self.LOCATORS["email_input"], email)

    def enter_password(self, password: str):
        """Enter password in the password field"""
        self.fill(self.LOCATORS["password_input"], password)

    def click_sign_in(self):
        """Click the Sign In button"""
        self.click(self.LOCATORS["submit_button"])

    def login(self, email: str, password: str):
        """Complete login flow"""
        self.goto()
        self.page.wait_for_load_state("networkidle", timeout=30000)
        self.page.wait_for_selector(self.LOCATORS["email_input"], timeout=10000)
        self.enter_email(email)
        self.enter_password(password)
        self.click_sign_in()
        # Wait for login to complete - check for projects page or user menu
        try:
            self.page.wait_for_selector('button:has-text("account_circle")', timeout=30000)
        except Exception:
            # Fallback: wait for URL change
            self.page.wait_for_timeout(5000)
        self.page.wait_for_load_state("networkidle", timeout=10000)

    def click_sign_up_link(self):
        """Navigate to Sign Up page"""
        self.click(self.LOCATORS["sign_up_link"])

    def click_forgot_password_link(self):
        """Navigate to Forgot Password page"""
        self.click(self.LOCATORS["forgot_password_link"])


    # === Getters ===
    def get_email_placeholder(self) -> str:
        """Get email input placeholder text"""
        return self.get_attribute(self.LOCATORS["email_input"], "placeholder")

    def get_password_placeholder(self) -> str:
        """Get password input placeholder text"""
        return self.get_attribute(self.LOCATORS["password_input"], "placeholder")
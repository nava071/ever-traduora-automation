"""
Ever Traduora - Page Object Model
Signup Page: Signup page elements and actions
"""
from playwright.sync_api import Page
from pages.base_page import BasePage


class SignupPage(BasePage):
    """Page object for the Signup page"""

    # === Locators (Single Source of Truth) ===
    LOCATORS = {
        "name_input": 'input[name="name"]',
        "email_input": 'input[type="email"]',
        "password_input": 'input[type="password"]',
        "confirm_password_input": 'input[name="confirmPassword"]',
        "submit_button": 'button[type="submit"]',
        "sign_in_link": 'a:has-text("Sign in")',
    }

    # === Page URLs ===
    URL = "/signup"

    def __init__(self, page: Page, base_url: str = ""):
        super().__init__(page, base_url)
        # Pre-resolve locators for convenience
        self.name_input = self.page.locator(self.LOCATORS["name_input"])
        self.email_input = self.page.locator(self.LOCATORS["email_input"])
        self.password_input = self.page.locator(self.LOCATORS["password_input"])
        self.confirm_password_input = self.page.locator(self.LOCATORS["confirm_password_input"])
        self.submit_button = self.page.locator(self.LOCATORS["submit_button"])

    # === Navigation ===
    def goto(self):
        """Navigate to signup page"""
        self.navigate_to(self.URL)

    # === Actions ===
    def enter_name(self, name: str):
        """Enter name in the name field"""
        self.fill(self.LOCATORS["name_input"], name)

    def enter_email(self, email: str):
        """Enter email in the email field"""
        self.fill(self.LOCATORS["email_input"], email)

    def enter_password(self, password: str):
        """Enter password in the password field"""
        self.fill(self.LOCATORS["password_input"], password)

    def enter_confirm_password(self, password: str):
        """Enter confirm password"""
        self.fill(self.LOCATORS["confirm_password_input"], password)

    def signup(self, name: str, email: str, password: str):
        """Complete signup flow"""
        self.goto()
        self.enter_name(name)
        self.enter_email(email)
        self.enter_password(password)
        self.enter_confirm_password(password)
        self.click_signup()
        self.page.wait_for_load_state("networkidle", timeout=30000)

    def click_signup(self):
        """Click the Sign Up button"""
        self.click(self.LOCATORS["submit_button"])

    def click_sign_in_link(self):
        """Navigate to Sign In page"""
        self.click(self.LOCATORS["sign_in_link"])

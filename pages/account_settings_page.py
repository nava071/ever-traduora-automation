"""
Ever Traduora - Page Object Model
Account Settings Page: Account settings page elements and actions
"""
from playwright.sync_api import Page
from pages.base_page import BasePage


class AccountSettingsPage(BasePage):
    """Page object for the Account Settings page"""

    # === Locators (Single Source of Truth) ===
    LOCATORS = {
        "page_heading": 'text="Account Settings"',
        "profile_heading": 'text="Your Profile"',
        "name_input": 'label:has-text("Name") ~ input, input[name="name"]',
        "email_input": 'label:has-text("Email") ~ input, input[name="email"]',
        "save_changes_button": 'button:has-text("Save changes")',
        "change_password_heading": 'text="Change Your Password"',
        "current_password_input": 'label:has-text("Current Password") ~ input, input[name="currentPassword"]',
        "new_password_input": 'label:has-text("New Password") ~ input, input[name="newPassword"]',
        "change_password_button": 'button:has-text("Change password")',
        "delete_account_button": 'button:has-text("Permanently delete my account")',
    }

    # === Page URLs ===
    URL = "/user-settings"

    def __init__(self, page: Page, base_url: str = ""):
        super().__init__(page, base_url)
        # Pre-resolve locators using Playwright's get_by_role for better reliability
        self.name_input = page.get_by_role("textbox", name="Name")
        self.email_input = page.get_by_role("textbox", name="Email address")
        self.save_changes_button = page.get_by_role("button", name="Save changes")
        self.current_password_input = page.get_by_role("textbox", name="Current Password")
        self.new_password_input = page.get_by_role("textbox", name="New Password")
        self.change_password_button = page.get_by_role("button", name="Change password")
        self.delete_account_button = page.get_by_role("button", name="Permanently delete my account")
        self.profile_heading = page.get_by_role("heading", name="Your Profile")
        self.change_password_heading = page.get_by_role("heading", name="Change Your Password")

    # === Navigation ===
    def goto(self):
        """Navigate to account settings page"""
        self.navigate_to(self.URL)

    # === Actions ===
    def update_name(self, name: str):
        """Update user name"""
        self.name_input.fill(name)

    def update_email(self, email: str):
        """Update user email"""
        self.email_input.fill(email)

    def save_changes(self):
        """Click Save Changes button"""
        self.save_changes_button.click()
        self.page.wait_for_load_state("networkidle", timeout=10000)

    def enter_current_password(self, password: str):
        """Enter current password"""
        self.current_password_input.fill(password)

    def enter_new_password(self, password: str):
        """Enter new password"""
        self.new_password_input.fill(password)

    def change_password(self, current_password: str, new_password: str):
        """Complete password change flow"""
        self.enter_current_password(current_password)
        self.enter_new_password(new_password)
        self.change_password_button.click()
        self.page.wait_for_load_state("networkidle", timeout=10000)

    def click_delete_account(self):
        """Click delete account button"""
        self.delete_account_button.click()

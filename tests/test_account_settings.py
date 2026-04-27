"""
Ever Traduora - Account Settings Tests (Page Object Model)
Test Suite: Account Settings Module
Follows SOLID principles and includes Allure reporting.

Page objects contain only locators and actions.
Tests use Playwright's built-in `expect` for assertions.
"""
import pytest
import allure
from playwright.sync_api import Page, expect
from pages import AccountSettingsPage, NavBar


@allure.epic("User Management")
@allure.feature("Account Settings")
class TestAccountSettings:
    """Account Settings page tests"""

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Navigation")
    @allure.description("Verify Account Settings is accessible from navigation menu")
    @allure.title("Navigate to Account Settings from Menu")
    def test_account_settings_accessible_from_nav(
        self, authenticated_page: Page, nav_bar: NavBar, account_settings_page: AccountSettingsPage, base_url: str
    ):
        """
        Verify Account Settings is accessible from navigation menu.
        Type: Functional - Navigation
        Priority: High
        """
        with allure.step("Open user menu"):
            nav_bar.open_user_menu()
        with allure.step("Click Account Settings"):
            nav_bar.go_to_account_settings()
        with allure.step("Verify URL is user-settings"):
            expect(authenticated_page).to_have_url(f"{base_url}/user-settings", timeout=10000)

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Profile Information")
    @allure.description("Verify Account Settings page shows profile information")
    @allure.title("Profile Information Display")
    def test_account_settings_shows_profile(
        self, authenticated_page: Page, account_settings_page: AccountSettingsPage
    ):
        """
        Verify Account Settings page shows profile information.
        Type: Functional - UI
        Priority: High
        """
        with allure.step("Navigate to account settings"):
            account_settings_page.goto()
        with allure.step("Verify page loads"):
            expect(account_settings_page.profile_heading).to_be_visible()
        with allure.step("Verify name field value"):
            expect(account_settings_page.name_input).to_be_visible()
        with allure.step("Verify email field value"):
            expect(account_settings_page.email_input).to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Form Validation")
    @allure.description("Verify Save Changes button is disabled without edits")
    @allure.title("Save Changes Button Disabled State")
    def test_save_changes_disabled_without_edits(
        self, authenticated_page: Page, account_settings_page: AccountSettingsPage
    ):
        """
        Verify Save Changes button is disabled without edits.
        Type: Functional - Validation
        Priority: Medium
        """
        with allure.step("Navigate to account settings"):
            account_settings_page.goto()
        with allure.step("Verify save button is disabled"):
            expect(account_settings_page.save_changes_button).to_be_disabled()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Form Validation")
    @allure.description("Verify Save Changes button is enabled after editing name")
    @allure.title("Save Changes Button Enabled After Edit")
    def test_save_changes_enabled_after_editing_name(
        self, authenticated_page: Page, account_settings_page: AccountSettingsPage
    ):
        """
        Verify Save Changes button is enabled after editing name.
        Type: Functional - Validation
        Priority: Medium
        """
        with allure.step("Navigate to account settings"):
            account_settings_page.goto()
        with allure.step("Update name field"):
            account_settings_page.update_name("Updated User")
        with allure.step("Verify save button is enabled"):
            expect(account_settings_page.save_changes_button).to_be_enabled()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Password Management")
    @allure.description("Verify Change Password section is visible")
    @allure.title("Change Password Section Visibility")
    def test_change_password_section_visible(
        self, authenticated_page: Page, account_settings_page: AccountSettingsPage
    ):
        """
        Verify Change Password section is visible.
        Type: Functional - UI
        Priority: Medium
        """
        with allure.step("Navigate to account settings"):
            account_settings_page.goto()
        with allure.step("Verify change password section is visible"):
            expect(account_settings_page.change_password_heading).to_be_visible()
            expect(account_settings_page.current_password_input).to_be_visible()
            expect(account_settings_page.new_password_input).to_be_visible()
        with allure.step("Verify change password button is disabled"):
            expect(account_settings_page.change_password_button).to_be_disabled()

    @allure.severity(allure.severity_level.MINOR)
    @allure.story("Account Management")
    @allure.description("Verify Delete Account button is visible")
    @allure.title("Delete Account Button Visibility")
    def test_delete_account_button_visible(
        self, authenticated_page: Page, account_settings_page: AccountSettingsPage
    ):
        """
        Verify Delete Account button is visible.
        Type: Functional - UI
        Priority: Low
        """
        with allure.step("Navigate to account settings"):
            account_settings_page.goto()
        with allure.step("Verify delete account button is visible"):
            expect(account_settings_page.delete_account_button).to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Navigation")
    @allure.description("Verify user menu shows logout option")
    @allure.title("User Menu Logout Option")
    def test_nav_user_menu_shows_logout_option(
        self, authenticated_page: Page, nav_bar: NavBar
    ):
        """
        Verify user menu shows logout option.
        Type: Functional - Navigation
        Priority: Medium
        """
        with allure.step("Open user menu"):
            nav_bar.open_user_menu()
        with allure.step("Verify logout option is visible"):
            expect(authenticated_page.locator(nav_bar.LOCATORS["logout_menu"])).to_be_visible()
        with allure.step("Verify account settings option is visible"):
            expect(authenticated_page.locator(nav_bar.LOCATORS["account_settings_menu"])).to_be_visible()
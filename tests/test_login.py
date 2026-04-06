"""
Ever Traduora - Login Tests (Page Object Model)
Test Suite: Authentication Module
Follows SOLID principles and includes Allure reporting.

Page objects contain only locators and actions.
Tests use Playwright's built-in `expect` for assertions.
"""
import pytest
import allure
from playwright.sync_api import Page, expect
from pages import LoginPage


@allure.epic("Authentication")
@allure.feature("Login")
@pytest.mark.smoke
@pytest.mark.regression
class TestLoginPage:
    """Login page UI and functionality tests"""

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("UI Elements")
    @allure.description("Verify all UI elements on login page are visible and correct")
    @allure.title("TC-001: Login Page UI Elements")
    def test_login_page_ui_elements(self, page: Page, login_page: LoginPage, base_url: str):
        """
        TC-001: Verify Login Page UI Elements
        Type: UI/Functional
        Priority: High
        """
        with allure.step("Navigate to login page"):
            login_page.goto()
        with allure.step("Verify login form elements are visible"):
            expect(page.locator(login_page.LOCATORS["email_input"])).to_be_visible()
            expect(page.locator(login_page.LOCATORS["password_input"])).to_be_visible()
            expect(page.locator(login_page.LOCATORS["submit_button"])).to_be_visible()
        with allure.step("Verify email placeholder text"):
            assert login_page.get_email_placeholder() == "Email"
        with allure.step("Verify password placeholder text"):
            assert login_page.get_password_placeholder() == "Password"

        login_page.take_screenshot("test_login_page_ui_elements")
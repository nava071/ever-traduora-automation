import pytest
import allure
import uuid
from playwright.sync_api import Page, expect

BASE_URL = "http://localhost:8081"


@allure.epic("Authentication")
@allure.feature("Signup")
class TestSignup:
    """Signup page tests"""

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Signup Page UI")
    @allure.description("Verify signup page renders with all required fields")
    @allure.title("TC-008: Signup Page UI Elements")
    def test_signup_page_renders(self, page: Page):
        """
        TC-008: Verify signup page UI elements are visible
        Type: Functional - UI
        Priority: Critical
        """
        with allure.step("Navigate to signup page"):
            page.goto(f"{BASE_URL}/signup")
        with allure.step("Verify signup heading is visible"):
            expect(page.get_by_role("heading", name="Create an account")).to_be_visible()
        with allure.step("Verify Name input field is visible"):
            expect(page.get_by_role("textbox", name="Name")).to_be_visible()
        with allure.step("Verify Email Address input field is visible"):
            expect(page.get_by_role("textbox", name="Email Address")).to_be_visible()
        with allure.step("Verify Password input field is visible"):
            expect(page.get_by_role("textbox", name="Password")).to_be_visible()
        with allure.step("Verify Get started button is disabled by default"):
            expect(page.get_by_role("button", name="Get started")).to_be_disabled()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Form Validation")
    @allure.description("Verify signup button becomes enabled when all form fields are filled")
    @allure.title("TC-010: Signup Button Enabled When Form Filled")
    def test_signup_button_enabled_when_form_filled(self, page: Page):
        """
        TC-010: Verify signup button enabled when form filled
        Type: Functional - Validation
        Priority: Medium
        """
        with allure.step("Navigate to signup page"):
            page.goto(f"{BASE_URL}/signup")
        with allure.step("Fill in Name field"):
            page.get_by_role("textbox", name="Name").fill("New User")
        with allure.step("Fill in Email Address field"):
            page.get_by_role("textbox", name="Email Address").fill("newuser@example.com")
        with allure.step("Fill in Password field"):
            page.get_by_role("textbox", name="Password").fill("Password123!")
        with allure.step("Verify Get started button is enabled"):
            expect(page.get_by_role("button", name="Get started")).to_be_enabled()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Signup Flow")
    @allure.description("Verify successful signup redirects to projects page")
    @allure.title("TC-011: Signup Redirects to Projects")
    def test_signup_redirects_to_projects(self, page: Page):
        """
        TC-011: Verify signup redirects to projects after success
        Type: Functional
        Priority: Critical
        """
        with allure.step("Generate unique email for signup"):
            unique_email = f"user_{uuid.uuid4().hex[:8]}@example.com"
        with allure.step("Navigate to signup page"):
            page.goto(f"{BASE_URL}/signup")
        with allure.step("Fill in Name field"):
            page.get_by_role("textbox", name="Name").fill("Test User")
        with allure.step("Fill in Email Address field"):
            page.get_by_role("textbox", name="Email Address").fill(unique_email)
        with allure.step("Fill in Password field"):
            page.get_by_role("textbox", name="Password").fill("Password123!")
        with allure.step("Click Get started button"):
            page.get_by_role("button", name="Get started").click()
        with allure.step("Wait for redirect to projects page"):
            page.wait_for_url(f"{BASE_URL}/projects")
        with allure.step("Verify Projects heading is visible"):
            expect(page.get_by_role("heading", name="Projects")).to_be_visible()

@allure.epic("Authentication")
@allure.feature("Login")
class TestLogin:
    """Login page tests"""

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Login Page UI")
    @allure.description("Verify login page renders with all required fields")
    @allure.title("TC-005: Login Page UI Elements")
    def test_login_page_renders(self, page: Page):
        """
        TC-005: Verify login page UI elements are visible
        Type: Functional - UI
        Priority: Critical
        """
        with allure.step("Navigate to login page"):
            page.goto(f"{BASE_URL}/login")
        with allure.step("Verify login heading is visible"):
            expect(page.get_by_role("heading", name="Sign in")).to_be_visible()
        with allure.step("Verify Email address input field is visible"):
            expect(page.get_by_role("textbox", name="Email address")).to_be_visible()
        with allure.step("Verify Password input field is visible"):
            expect(page.get_by_role("textbox", name="Password")).to_be_visible()
        with allure.step("Verify Sign in button is disabled by default"):
            expect(page.get_by_role("button", name="Sign in")).to_be_disabled()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Form Validation")
    @allure.description("Verify login button becomes enabled when form fields are filled")
    @allure.title("TC-006: Login Button Enabled When Form Filled")
    def test_login_button_enabled_when_form_filled(self, page: Page):
        """
        TC-006: Verify login button enabled when form filled
        Type: Functional - Validation
        Priority: Medium
        """
        with allure.step("Navigate to login page"):
            page.goto(f"{BASE_URL}/login")
        with allure.step("Fill in Email address field"):
            page.get_by_role("textbox", name="Email address").fill("user@example.com")
        with allure.step("Fill in Password field"):
            page.get_by_role("textbox", name="Password").fill("password")
        with allure.step("Verify Sign in button is enabled"):
            expect(page.get_by_role("button", name="Sign in")).to_be_enabled()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Failed Login")
    @allure.description("Verify login with invalid credentials shows error message")
    @allure.title("TC-007: Login Invalid Credentials Shows Error")
    def test_login_invalid_credentials_shows_error(self, page: Page):
        """
        TC-007: Verify login with invalid credentials shows error
        Type: Functional - Security
        Priority: Critical
        """
        with allure.step("Navigate to login page"):
            page.goto(f"{BASE_URL}/login")
        with allure.step("Enter invalid email"):
            page.get_by_role("textbox", name="Email address").fill("wrong@example.com")
        with allure.step("Enter invalid password"):
            page.get_by_role("textbox", name="Password").fill("wrongpassword")
        with allure.step("Click Sign in button"):
            page.get_by_role("button", name="Sign in").click()
        with allure.step("Verify error message is displayed"):
            expect(page.get_by_text("Error, unauthorized.")).to_be_visible()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Successful Login")
    @allure.description("Verify login with valid credentials redirects to projects page")
    @allure.title("TC-008: Login With Valid Credentials Redirects")
    def test_login_valid_credentials_redirects_to_projects(self, page: Page):
        """
        TC-008: Verify login redirects to projects on success
        Type: Functional
        Priority: Critical
        """
        with allure.step("Navigate to login page"):
            page.goto(f"{BASE_URL}/login")
        with allure.step("Enter valid email"):
            page.get_by_role("textbox", name="Email address").fill("testuser@example.com")
        with allure.step("Enter valid password"):
            page.get_by_role("textbox", name="Password").fill("Password123!")
        with allure.step("Click Sign in button"):
            page.get_by_role("button", name="Sign in").click()
        with allure.step("Wait for redirect to projects page"):
            page.wait_for_url(f"{BASE_URL}/projects")
        with allure.step("Verify Projects heading is visible"):
            expect(page.get_by_role("heading", name="Projects")).to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Navigation")
    @allure.description("Verify forgot password link is visible on login page")
    @allure.title("TC-015: Forgot Password Link Visible")
    def test_forgot_password_link_visible(self, page: Page):
        """
        TC-015: Verify forgot password link is visible
        Type: Navigation
        Priority: Medium
        """
        with allure.step("Navigate to login page"):
            page.goto(f"{BASE_URL}/login")
        with allure.step("Verify Forgot your password? link is visible"):
            expect(page.get_by_role("link", name="Forgot your password?")).to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Navigation")
    @allure.description("Verify forgot password link navigates to forgot password page")
    @allure.title("TC-016: Forgot Password Link Navigation")
    def test_forgot_password_link_navigates(self, page: Page):
        """
        TC-016: Verify forgot password link navigates correctly
        Type: Navigation
        Priority: Medium
        """
        with allure.step("Navigate to login page"):
            page.goto(f"{BASE_URL}/login")
        with allure.step("Click Forgot your password? link"):
            page.get_by_role("link", name="Forgot your password?").click()
        with allure.step("Verify navigated to forgot password page"):
            expect(page).to_have_url(f"{BASE_URL}/forgot-password")

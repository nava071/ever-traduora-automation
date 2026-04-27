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
from pages import LoginPage, SignupPage, ForgotPasswordPage, ProjectsPage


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

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Successful Login")
    @allure.description("Verify login with valid credentials redirects to projects page")
    @allure.title("TC-002: Login with Valid Credentials")
    def test_login_with_valid_credentials(
        self,
        page: Page,
        login_page: LoginPage,
        base_url: str,
        admin_credentials: dict,
    ):
        """
        TC-002: Verify Login with Valid Credentials
        Type: Functional - Smoke
        Priority: Critical
        """
        with allure.step("Login with admin credentials"):
            login_page.login(admin_credentials["email"], admin_credentials["password"])
        with allure.step("Verify redirect to projects page"):
            expect(page).to_have_url(f"{base_url}/projects", timeout=10000)

        login_page.take_screenshot("test_login_valid_credentials_success")

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Failed Login")
    @allure.description("Verify login with invalid credentials shows error")
    @allure.title("TC-003: Login with Invalid Credentials")
    def test_login_with_invalid_credentials(self, page: Page, login_page: LoginPage, base_url: str):
        """
        TC-003: Verify Login with Invalid Credentials
        Type: Functional - Security
        Priority: High
        """
        with allure.step("Navigate to login page"):
            login_page.goto()
        with allure.step("Enter invalid credentials"):
            login_page.enter_email("invalid@example.com")
            login_page.enter_password("wrongpassword")
            login_page.click_sign_in()
        with allure.step("Verify user stays on login page"):
            expect(page).to_have_url(f"{base_url}/login")

        login_page.take_screenshot("test_login_invalid_credentials")

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Form Validation")
    @allure.description("Verify login form validation with empty fields")
    @allure.title("TC-004: Login with Empty Form")
    def test_login_with_empty_form(self, page: Page, login_page: LoginPage, base_url: str):
        """
        TC-004: Verify Login with Empty Form
        Type: Functional - Validation
        Priority: Medium
        """
        with allure.step("Navigate to login page"):
            login_page.goto()
        with allure.step("Click submit without entering data"):
            login_page.click_sign_in()
        with allure.step("Verify user stays on login page"):
            expect(page).to_have_url(f"{base_url}/login")

        login_page.take_screenshot("test_login_empty_form")

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Navigation")
    @allure.description("Verify signup link navigates to signup page")
    @allure.title("TC-005: Navigate to Signup from Login")
    def test_login_navigate_to_signup(
        self, page: Page, login_page: LoginPage, signup_page: SignupPage, base_url: str
    ):
        """
        TC-005: Verify Signup Link from Login Page
        Type: Navigation
        Priority: Medium
        """
        with allure.step("Navigate to login page"):
            login_page.goto()
        with allure.step("Click signup link"):
            login_page.click_sign_up_link()
        with allure.step("Verify signup page loads"):
            expect(page.locator(signup_page.LOCATORS["name_input"])).to_be_visible()

        login_page.take_screenshot("test_login_to_signup_navigation")

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Navigation")
    @allure.description("Verify forgot password link navigates correctly")
    @allure.title("TC-006: Navigate to Forgot Password from Login")
    def test_login_navigate_to_forgot_password(
        self, page: Page, login_page: LoginPage, forgot_password_page: ForgotPasswordPage, base_url: str
    ):
        """
        TC-006: Verify Forgot Password Link from Login Page
        Type: Navigation
        Priority: Medium
        """
        with allure.step("Navigate to login page"):
            login_page.goto()
        with allure.step("Click forgot password link"):
            login_page.click_forgot_password_link()
        with allure.step("Verify forgot password page loads"):
            expect(page.locator(forgot_password_page.LOCATORS["email_input"])).to_be_visible()

        login_page.take_screenshot("test_login_to_forgot_password_navigation")


@allure.epic("Authentication")
@allure.feature("Session Management")
@pytest.mark.smoke
@pytest.mark.auth
class TestUserAuthentication:
    """User authentication flow tests"""

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Logout")
    @allure.description("Verify logout functionality and redirect to login")
    @allure.title("TC-007: Logout Functionality")
    def test_logout_functionality(
        self,
        page: Page,
        login_page: LoginPage,
        projects_page: ProjectsPage,
        base_url: str,
        admin_credentials: dict,
    ):
        """
        TC-007: Verify Logout Functionality
        Type: Functional - Security
        Priority: Critical
        """
        with allure.step("Login with admin credentials"):
            login_page.login(admin_credentials["email"], admin_credentials["password"])
        with allure.step("Verify redirect to projects page"):
            expect(page).to_have_url(f"{base_url}/projects", timeout=10000)
        with allure.step("Logout via navigation menu"):
            projects_page.logout()
        with allure.step("Verify redirect to login page"):
            expect(page).to_have_url(f"{base_url}/login", timeout=10000)
        with allure.step("Navigate to protected route"):
            projects_page.goto()
        with allure.step("Verify redirect to login page"):
            expect(page).to_have_url(f"{base_url}/login")

        login_page.take_screenshot("test_logout_and_redirect")

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Security")
    @allure.description("Verify protected routes redirect unauthenticated users")
    @allure.title("TC-008: Protected Routes Redirect")
    def test_protected_route_without_auth(self, page: Page, projects_page: ProjectsPage, login_page: LoginPage, base_url: str):
        """
        TC-008: Verify Protected Routes Redirect to Login
        Type: Security
        Priority: Critical
        """
        with allure.step("Navigate to protected projects page"):
            projects_page.goto()
        with allure.step("Verify redirect to login page"):
            expect(page).to_have_url(f"{base_url}/login")

        projects_page.take_screenshot("test_protected_route_redirect")
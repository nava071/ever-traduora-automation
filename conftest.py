"""
Ever Traduora - Pytest Configuration and Fixtures
Updated with:
  - Page Object Model support (SOLID principles)
  - Structured logging with rotation
  - Allure & pytest-html reporting
  - Screenshot capture on failure
"""
import os
import logging
import pytest
import allure
from dotenv import load_dotenv
from pages import (
    LoginPage,
    SignupPage,
    ForgotPasswordPage,
    ProjectsPage,
    AccountSettingsPage,
    NavBar,
)
from utils.logger import setup_logging, TestLogger

# Load environment variables
load_dotenv()

BASE_URL = os.getenv("BASE_URL", "http://localhost:8081")
MAILPIT_URL = os.getenv("MAILPIT_URL", "http://localhost:8025")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")


# === Logging Setup ===

@pytest.fixture(scope="session", autouse=True)
def setup_framework_logging():
    """
    Configure framework-level logging for the session.
    This runs once at the start of the test execution.
    """
    setup_logging(level=LOG_LEVEL, log_to_file=True, log_to_console=True)
    logging.getLogger(__name__).info("Test framework logging initialized")


# === Pytest CLI Options ===

def pytest_addoption(parser):
    """Add custom CLI options"""
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode"
    )
    parser.addoption(
        "--framework-log-level",
        action="store",
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        help="Set the framework logging level"
    )


# === Data Fixtures ===

@pytest.fixture(scope="session")
def admin_credentials() -> dict:
    """Return admin login credentials"""
    return {"email": ADMIN_EMAIL, "password": ADMIN_PASSWORD}


@pytest.fixture(scope="function")
def screenshots_dir(request) -> str:
    """Return screenshots directory path"""
    screenshots = os.path.join(os.path.dirname(__file__), "screenshots")
    os.makedirs(screenshots, exist_ok=True)
    return screenshots


# === Page Object Fixtures ===

@pytest.fixture
def login_page(page, base_url) -> LoginPage:
    """Provide LoginPage page object"""
    return LoginPage(page, base_url)


@pytest.fixture
def signup_page(page, base_url) -> SignupPage:
    """Provide SignupPage page object"""
    return SignupPage(page, base_url)


@pytest.fixture
def forgot_password_page(page, base_url) -> ForgotPasswordPage:
    """Provide ForgotPasswordPage page object"""
    return ForgotPasswordPage(page, base_url)


@pytest.fixture
def projects_page(page, base_url) -> ProjectsPage:
    """Provide ProjectsPage page object"""
    return ProjectsPage(page, base_url)


@pytest.fixture
def account_settings_page(page, base_url) -> AccountSettingsPage:
    """Provide AccountSettingsPage page object"""
    return AccountSettingsPage(page, base_url)


@pytest.fixture
def nav_bar(page, base_url) -> NavBar:
    """Provide NavBar page object"""
    return NavBar(page, base_url)


# === Logging Fixture ===

@pytest.fixture
def test_logger(request) -> TestLogger:
    """Provide a test-specific logger"""
    return TestLogger(request.node.name)


# === Test User Credentials ===

TEST_EMAIL = os.getenv("TEST_EMAIL", "")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "")
TEST_NAME = os.getenv("TEST_NAME", "")

# Debug: Print credentials being used
logging.getLogger(__name__).info(f"Using test email: {TEST_EMAIL}")


@pytest.fixture(scope="session")
def test_credentials() -> dict:
    """Return test user credentials"""
    return {"email": TEST_EMAIL, "password": TEST_PASSWORD, "name": TEST_NAME}


# === Authenticated Page Fixture ===

@pytest.fixture
def authenticated_page(page, test_credentials) -> object:
    """
    Provide an authenticated page object (page is logged-in state).
    Uses the exact same approach as explore_ui.py which works.
    """
    # Navigate to login page - exact same as explore_ui.py
    page.goto(f"{BASE_URL}/login")
    page.wait_for_load_state("networkidle")
    page.fill('input[type="email"]', test_credentials["email"])
    page.fill('input[type="password"]', test_credentials["password"])
    page.click('button:has-text("Sign in")')
    page.wait_for_load_state("networkidle")
    
    # Wait for user menu to appear (indicates successful login)
    try:
        page.wait_for_selector('button:has-text("account_circle")', timeout=30000)
    except Exception:
        # Take screenshot for debugging
        page.screenshot(path="screenshots/debug_login_failure.png", full_page=True)
        logging.getLogger(__name__).debug(f"Login failure screenshot saved. Current URL: {page.url}")
        # Log page content for debugging
        body_text = page.inner_text('body')
        logging.getLogger(__name__).debug(f"Page body text (first 500 chars): {body_text[:500]}")
        raise
    
    return page


# === Reporting Hooks ===

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Capture test results for reporting and attach screenshots.
    Integrates with Allure and pytest-html.
    """
    outcome = yield
    rep = outcome.get_result()

    # Store result for fixture access
    setattr(item, f"rep_{rep.when}", rep)

    # Only handle failures/errors
    if rep.failed:
        error_message = f"{rep.longrepr}" if hasattr(rep, "longrepr") else str(rep)
        error_details = error_message[:500]  # Limit error message length

        # Attach error info to Allure
        try:
            allure.attach(
                error_details,
                name="Error Details",
                attachment_type=allure.attachment_type.TEXT,
            )
        except Exception:
            pass

    # Attach screenshots on failure from Playwright
    if rep.failed and hasattr(item, "funcargs"):
        page = item.funcargs.get("page")
        if page:
            try:
                screenshot = page.screenshot(full_page=True)
                allure.attach(
                    screenshot,
                    name=f"screenshot_{rep.when}",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception:
                pass


# === Session Lifecycle Hooks ===

def pytest_sessionstart(session):
    """Report session start"""
    logging.getLogger(__name__).info("=" * 60)
    logging.getLogger(__name__).info("Test session starting")
    logging.getLogger(__name__).info(f"Base URL: {session.config.getoption('--base-url', None)}")
    logging.getLogger(__name__).info("=" * 60)


def pytest_sessionfinish(session, exitstatus):
    """Report session finish"""
    logging.getLogger(__name__).info("=" * 60)
    logging.getLogger(__name__).info(f"Test session finished with exit status: {exitstatus}")
    logging.getLogger(__name__).info("=" * 60)


def pytest_terminal_summary(terminalreporter, exitstatus, config):
    """Add custom summary to terminal output"""
    terminalreporter.write_sep("=", "Test Execution Summary")
    
    passed = len(terminalreporter.stats.get("passed", []))
    failed = len(terminalreporter.stats.get("failed", []))
    skipped = len(terminalreporter.stats.get("skipped", []))
    total = passed + failed + skipped
    
    terminalreporter.write_line(f"Total: {total} | Passed: {passed} | Failed: {failed} | Skipped: {skipped}")
    
    # Report directory info
    reports_dir = os.path.join(os.path.dirname(__file__), "reports")
    allure_dir = os.path.join(reports_dir, "allure-results")
    html_report = os.path.join(reports_dir, "report.html")
    
    terminalreporter.write_line(f"\nReports:")
    terminalreporter.write_line(f"  Allure results: {allure_dir}")
    terminalreporter.write_line(f"  HTML report: {html_report}")
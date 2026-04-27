import pytest
import allure
import uuid
from playwright.sync_api import Page, expect

BASE_URL = "http://localhost:8081"


@pytest.fixture
def api_keys_page(authenticated_page: Page):
    """Creates a project and navigates to its API Keys page."""
    project_name = f"API {uuid.uuid4().hex[:6]}"
    authenticated_page.goto(f"{BASE_URL}/projects")
    authenticated_page.get_by_role("button", name="add New Project").first().click()
    authenticated_page.get_by_role("textbox", name="Project Name").fill(project_name)
    authenticated_page.get_by_role("button", name="Create").click()
    authenticated_page.wait_for_url(f"{BASE_URL}/projects")
    authenticated_page.get_by_role("heading", name=project_name).click()
    authenticated_page.wait_for_url_pattern(r".*/projects/.*/translations")
    authenticated_page.get_by_role("link", name="https API Keys").click()
    authenticated_page.wait_for_url_pattern(r".*/projects/.*/api")
    yield authenticated_page


@allure.epic("Project Management")
@allure.feature("Project API Keys")
class TestApiKeys:
    """Project API Keys page tests"""

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Empty State")
    @allure.description("Verify API keys page shows empty state when no API clients exist")
    @allure.title("TC-020: API Keys Page Empty State")
    def test_api_keys_page_shows_empty_state(self, api_keys_page: Page):
        """
        TC-020: Verify API keys page shows empty state
        Type: Functional
        Priority: Critical
        """
        with allure.step("Navigate to API keys page via fixture"):
            # Fixture already navigates to API keys page
            pass
        with allure.step("Verify empty state message is visible"):
            expect(api_keys_page.get_by_role("heading", name="No API clients created yet")).to_be_visible()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("API Client Management")
    @allure.description("Verify Add API client button is visible on API keys page")
    @allure.title("TC-020: Add API Client Button Visible")
    def test_add_api_client_button_visible(self, api_keys_page: Page):
        """
        TC-020: Verify Add API client button is visible
        Type: Functional
        Priority: Critical
        """
        with allure.step("Navigate to API keys page via fixture"):
            # Fixture already navigates to API keys page
            pass
        with allure.step("Verify Add API client button is visible"):
            expect(api_keys_page.get_by_role("button", name="add Add API client").first()).to_be_visible()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Page UI")
    @allure.description("Verify API keys page heading is visible")
    @allure.title("TC-020: API Keys Page Heading")
    def test_api_keys_page_heading(self, api_keys_page: Page):
        """
        TC-020: Verify API keys page heading is visible
        Type: Functional
        Priority: Critical
        """
        with allure.step("Navigate to API keys page via fixture"):
            # Fixture already navigates to API keys page
            pass
        with allure.step("Verify API Keys heading is visible"):
            expect(api_keys_page.get_by_role("heading", name="API Keys")).to_be_visible()
import pytest
import allure
import uuid
from playwright.sync_api import Page, expect

BASE_URL = "http://localhost:8081"


@pytest.fixture
def settings_page(authenticated_page: Page):
    """Creates a project and navigates to its Project Settings page."""
    project_name = f"Settings {uuid.uuid4().hex[:6]}"
    authenticated_page.goto(f"{BASE_URL}/projects")
    authenticated_page.get_by_role("button", name="add New Project").first().click()
    authenticated_page.get_by_role("textbox", name="Project Name").fill(project_name)
    authenticated_page.get_by_role("textbox", name="Project Description").fill("Original description")
    authenticated_page.get_by_role("button", name="Create").click()
    authenticated_page.wait_for_url(f"{BASE_URL}/projects")
    authenticated_page.get_by_role("heading", name=project_name).click()
    authenticated_page.wait_for_url_pattern(r".*/projects/.*/translations")
    authenticated_page.get_by_role("link", name="settings_applications Project Settings").click()
    authenticated_page.wait_for_url_pattern(r".*/projects/.*/settings")
    yield authenticated_page, project_name


@allure.epic("Project Management")
@allure.feature("Project Settings")
class TestProjectSettings:
    """Project Settings page tests"""

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Settings Page UI")
    @allure.description("Verify settings page shows project name and description details")
    @allure.title("TC-023: Settings Page Shows Project Details")
    def test_settings_page_shows_project_details(self, settings_page):
        """
        TC-023: Verify settings page shows project details
        Type: Functional
        Priority: Critical
        """
        page, project_name = settings_page
        with allure.step("Navigate to settings page via fixture"):
            # Fixture already navigates to settings page
            pass
        with allure.step("Verify Project Settings heading is visible"):
            expect(page.get_by_role("heading", name="Project Settings")).to_be_visible()
        with allure.step("Verify Project Name input has correct value"):
            expect(page.get_by_role("textbox", name="Project Name")).to_have_value(project_name)
        with allure.step("Verify Project Description input has correct value"):
            expect(page.get_by_role("textbox", name="Project Description")).to_have_value("Original description")

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Settings Page UI")
    @allure.description("Verify settings page shows plan information")
    @allure.title("TC-023: Settings Shows Plan Info")
    def test_settings_shows_plan_info(self, settings_page):
        """
        TC-023: Verify settings page shows plan information
        Type: Functional
        Priority: Medium
        """
        page, _ = settings_page
        with allure.step("Navigate to settings page via fixture"):
            # Fixture already navigates to settings page
            pass
        with allure.step("Verify plan name 'Open source' is displayed"):
            expect(page.get_by_text("Plan name: Open source")).to_be_visible()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Settings Update")
    @allure.description("Verify saving project name changes works correctly")
    @allure.title("TC-023: Save Changes Updates Project Name")
    def test_save_changes_updates_project_name(self, settings_page):
        """
        TC-023: Verify saving project name changes works correctly
        Type: Functional
        Priority: Critical
        """
        page, _ = settings_page
        with allure.step("Generate new unique project name"):
            new_name = f"Renamed {uuid.uuid4().hex[:6]}"
        with allure.step("Update Project Name input"):
            page.get_by_role("textbox", name="Project Name").fill(new_name)
        with allure.step("Click Save changes button"):
            page.get_by_role("button", name="Save changes").click()
        with allure.step("Verify Project Name input has new value"):
            expect(page.get_by_role("textbox", name="Project Name")).to_have_value(new_name)

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Project Deletion")
    @allure.description("Verify delete project button is visible in settings page")
    @allure.title("TC-024: Delete Project Button Visible")
    def test_delete_project_button_visible(self, settings_page):
        """
        TC-024: Verify delete project button is visible
        Type: Functional
        Priority: Critical
        """
        page, _ = settings_page
        with allure.step("Navigate to settings page via fixture"):
            # Fixture already navigates to settings page
            pass
        with allure.step("Verify Delete project button is visible"):
            expect(page.get_by_role("button", name="Delete project")).to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Settings Update")
    @allure.description("Verify cancel button reverts project name changes")
    @allure.title("TC-023: Cancel Reverts Changes")
    def test_cancel_reverts_changes(self, settings_page):
        """
        TC-023: Verify cancel button reverts changes
        Type: Functional
        Priority: Medium
        """
        page, project_name = settings_page
        with allure.step("Update Project Name to temporary value"):
            page.get_by_role("textbox", name="Project Name").fill("Should Not Save")
        with allure.step("Click Cancel button"):
            page.get_by_role("button", name="Cancel").click()
        with allure.step("Verify Project Name reverts to original value"):
            expect(page.get_by_role("textbox", name="Project Name")).to_have_value(project_name)
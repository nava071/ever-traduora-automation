import pytest
import allure
import uuid
from playwright.sync_api import Page, expect

BASE_URL = "http://localhost:8081"


@pytest.fixture
def team_page(authenticated_page: Page):
    """Creates a project and navigates to its Team page."""
    project_name = f"Team {uuid.uuid4().hex[:6]}"
    authenticated_page.goto(f"{BASE_URL}/projects")
    authenticated_page.get_by_role("button", name="add New Project").first().click()
    authenticated_page.get_by_role("textbox", name="Project Name").fill(project_name)
    authenticated_page.get_by_role("button", name="Create").click()
    authenticated_page.wait_for_url(f"{BASE_URL}/projects")
    authenticated_page.get_by_role("heading", name=project_name).click()
    authenticated_page.wait_for_url_pattern(r".*/projects/.*/translations")
    authenticated_page.get_by_role("link", name="people Team").click()
    authenticated_page.wait_for_url_pattern(r".*/projects/.*/team")
    yield authenticated_page


@allure.epic("Project Management")
@allure.feature("Project Team")
class TestTeam:
    """Project Team page tests"""

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Team Members")
    @allure.description("Verify team page shows current user as team member")
    @allure.title("TC-019: Team Page Shows Current User")
    def test_team_page_shows_current_user(self, team_page: Page):
        """
        TC-019: Verify team page shows current user
        Type: Functional
        Priority: Critical
        """
        with allure.step("Navigate to team page via fixture"):
            # Fixture already navigates to team page
            pass
        with allure.step("Verify Project Team heading is visible"):
            expect(team_page.get_by_role("heading", name="Project Team")).to_be_visible()
        with allure.step("Verify current user email is displayed"):
            expect(team_page.get_by_text("Test User testuser@example.com")).to_be_visible()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Team Roles")
    @allure.description("Verify current user has Admin role in project team")
    @allure.title("TC-019: Current User Admin Role")
    def test_current_user_has_admin_role(self, team_page: Page):
        """
        TC-019: Verify current user has Admin role
        Type: Functional
        Priority: Critical
        """
        with allure.step("Navigate to team page via fixture"):
            # Fixture already navigates to team page
            pass
        with allure.step("Verify Admin role is displayed for current user"):
            expect(team_page.get_by_text("Admin")).to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Team Management")
    @allure.description("Verify Add team member button is visible on team page")
    @allure.title("TC-019: Add Team Member Button Visible")
    def test_add_team_member_button_visible(self, team_page: Page):
        """
        TC-019: Verify Add team member button is visible
        Type: Functional
        Priority: Medium
        """
        with allure.step("Navigate to team page via fixture"):
            # Fixture already navigates to team page
            pass
        with allure.step("Verify Add team member button is visible"):
            expect(team_page.get_by_role("button", name="add Add team member")).to_be_visible()
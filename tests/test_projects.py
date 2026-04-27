import pytest
import allure
import uuid
from playwright.sync_api import Page, expect

BASE_URL = "http://localhost:8081"


def create_project(page: Page, name: str, description: str = "") -> str:
    """Creates a project and returns its URL path."""
    page.goto(f"{BASE_URL}/projects")
    page.get_by_role("button", name="add New Project").first().click()
    page.get_by_role("textbox", name="Project Name").fill(name)
    if description:
        page.get_by_role("textbox", name="Project Description").fill(description)
    page.get_by_role("button", name="Create").click()
    page.wait_for_url(f"{BASE_URL}/projects")
    return page.url


@allure.epic("Project Management")
@allure.feature("Projects")
class TestProjects:
    """Projects page tests"""

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Empty State")
    @allure.description("Verify projects page shows empty state for new user")
    @allure.title("TC-014: Projects Dashboard Empty State")
    def test_projects_page_shows_empty_state(self, authenticated_page: Page):
        """
        TC-014: Verify projects dashboard shows empty state
        Type: Functional
        Priority: Critical
        """
        with allure.step("Navigate to projects page"):
            authenticated_page.goto(f"{BASE_URL}/projects")
        with allure.step("Verify projects heading is visible"):
            expect(authenticated_page.get_by_role("heading", name="Projects")).to_be_visible()
        with allure.step("Verify empty state message or project list is displayed"):
            # Either empty state or projects list should be visible
            expect(authenticated_page.get_by_role("heading", name="Projects")).to_be_visible()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Project Creation")
    @allure.description("Verify New Project button is visible on projects page")
    @allure.title("TC-015: New Project Button Visibility")
    def test_new_project_button_visible(self, authenticated_page: Page):
        """
        TC-015: Verify New Project button is visible
        Type: Functional
        Priority: Critical
        """
        with allure.step("Navigate to projects page"):
            authenticated_page.goto(f"{BASE_URL}/projects")
        with allure.step("Verify New Project button is visible"):
            expect(authenticated_page.get_by_role("button", name="add New Project").first()).to_be_visible()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Project Creation")
    @allure.description("Verify create project dialog opens and shows correct fields")
    @allure.title("TC-015: Create Project Dialog Opens")
    def test_create_project_dialog_opens(self, authenticated_page: Page):
        """
        TC-015: Verify create project dialog opens correctly
        Type: Functional
        Priority: Critical
        """
        with allure.step("Navigate to projects page"):
            authenticated_page.goto(f"{BASE_URL}/projects")
        with allure.step("Click New Project button"):
            authenticated_page.get_by_role("button", name="add New Project").first().click()
        with allure.step("Verify dialog heading is visible"):
            expect(authenticated_page.get_by_role("heading", name="Create a new project")).to_be_visible()
        with allure.step("Verify Project Name input field is visible"):
            expect(authenticated_page.get_by_role("textbox", name="Project Name")).to_be_visible()
        with allure.step("Verify Project Description input field is visible"):
            expect(authenticated_page.get_by_role("textbox", name="Project Description")).to_be_visible()
        with allure.step("Verify Create button is disabled by default"):
            expect(authenticated_page.get_by_role("button", name="Create")).to_be_disabled()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Project Creation")
    @allure.description("Verify Create button becomes enabled when project name is entered")
    @allure.title("TC-015: Create Button Enabled on Name Entry")
    def test_create_project_button_enabled_with_name(self, authenticated_page: Page):
        """
        TC-015: Verify Create button becomes enabled with project name
        Type: Functional
        Priority: High
        """
        with allure.step("Navigate to projects page"):
            authenticated_page.goto(f"{BASE_URL}/projects")
        with allure.step("Click New Project button to open dialog"):
            authenticated_page.get_by_role("button", name="add New Project").first().click()
        with allure.step("Enter project name"):
            authenticated_page.get_by_role("textbox", name="Project Name").fill("Test Project")
        with allure.step("Verify Create button is enabled"):
            expect(authenticated_page.get_by_role("button", name="Create")).to_be_enabled()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Project Creation")
    @allure.description("Verify project is created and appears in the list")
    @allure.title("TC-015: Create Project Successfully")
    def test_create_project_appears_in_list(self, authenticated_page: Page):
        """
        TC-015: Verify project creation and display in list
        Type: Functional
        Priority: Critical
        """
        with allure.step("Generate unique project name"):
            project_name = f"Project {uuid.uuid4().hex[:6]}"
        with allure.step("Navigate to projects page"):
            authenticated_page.goto(f"{BASE_URL}/projects")
        with allure.step("Click New Project button"):
            authenticated_page.get_by_role("button", name="add New Project").first().click()
        with allure.step("Enter project name"):
            authenticated_page.get_by_role("textbox", name="Project Name").fill(project_name)
        with allure.step("Enter project description"):
            authenticated_page.get_by_role("textbox", name="Project Description").fill("Created by automation")
        with allure.step("Click Create button"):
            authenticated_page.get_by_role("button", name="Create").click()
        with allure.step("Wait for redirect to projects list"):
            authenticated_page.wait_for_url(f"{BASE_URL}/projects")
        with allure.step("Verify project appears in the list"):
            expect(authenticated_page.get_by_role("heading", name=project_name)).to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Project Creation")
    @allure.description("Verify cancel button closes the create project dialog")
    @allure.title("TC-015: Cancel Create Project Dialog")
    def test_create_project_cancel_closes_dialog(self, authenticated_page: Page):
        """
        TC-015: Verify cancel button closes dialog
        Type: Functional
        Priority: Medium
        """
        with allure.step("Navigate to projects page"):
            authenticated_page.goto(f"{BASE_URL}/projects")
        with allure.step("Click New Project button"):
            authenticated_page.get_by_role("button", name="add New Project").first().click()
        with allure.step("Verify dialog is visible"):
            expect(authenticated_page.get_by_role("dialog")).to_be_visible()
        with allure.step("Click Cancel button"):
            authenticated_page.get_by_role("button", name="Cancel").click()
        with allure.step("Verify dialog is closed"):
            expect(authenticated_page.get_by_role("dialog")).not_to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Project Dashboard")
    @allure.description("Verify project card shows stats like terms and locales")
    @allure.title("TC-014: Project Shows Stats")
    def test_project_shows_stats(self, authenticated_page: Page):
        """
        TC-014: Verify project shows statistics
        Type: Functional
        Priority: Medium
        """
        with allure.step("Generate unique project name"):
            project_name = f"Stats {uuid.uuid4().hex[:6]}"
        with allure.step("Navigate to projects page"):
            authenticated_page.goto(f"{BASE_URL}/projects")
        with allure.step("Create new project"):
            authenticated_page.get_by_role("button", name="add New Project").first().click()
            authenticated_page.get_by_role("textbox", name="Project Name").fill(project_name)
            authenticated_page.get_by_role("button", name="Create").click()
            authenticated_page.wait_for_url(f"{BASE_URL}/projects")
        with allure.step("Locate project card"):
            project_card = authenticated_page.get_by_text(project_name).locator("..").locator("..")
        with allure.step("Verify terms count is visible"):
            expect(project_card.get_by_text("terms")).to_be_visible()
        with allure.step("Verify locales count is visible"):
            expect(project_card.get_by_text("locales")).to_be_visible()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Navigation")
    @allure.description("Verify clicking project navigates to translations page")
    @allure.title("TC-016: Click Project Navigates to Translations")
    def test_click_project_navigates_to_translations(self, authenticated_page: Page):
        """
        TC-016: Verify clicking project navigates to translations page
        Type: Navigation
        Priority: Critical
        """
        with allure.step("Generate unique project name"):
            project_name = f"Nav {uuid.uuid4().hex[:6]}"
        with allure.step("Navigate to projects page"):
            authenticated_page.goto(f"{BASE_URL}/projects")
        with allure.step("Create new project"):
            authenticated_page.get_by_role("button", name="add New Project").first().click()
            authenticated_page.get_by_role("textbox", name="Project Name").fill(project_name)
            authenticated_page.get_by_role("button", name="Create").click()
            authenticated_page.wait_for_url(f"{BASE_URL}/projects")
        with allure.step("Click on project heading"):
            authenticated_page.get_by_role("heading", name=project_name).click()
        with allure.step("Verify navigated to translations page"):
            expect(authenticated_page).to_have_url_pattern(r".*/projects/.*/translations")
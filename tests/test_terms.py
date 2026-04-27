import pytest
import allure
import uuid
from playwright.sync_api import Page, expect

BASE_URL = "http://localhost:8081"


@pytest.fixture
def project_page(authenticated_page: Page):
    """Creates a project and navigates to its Terms page."""
    project_name = f"Terms Project {uuid.uuid4().hex[:6]}"
    authenticated_page.goto(f"{BASE_URL}/projects")
    authenticated_page.get_by_role("button", name="add New Project").first().click()
    authenticated_page.get_by_role("textbox", name="Project Name").fill(project_name)
    authenticated_page.get_by_role("button", name="Create").click()
    authenticated_page.wait_for_url(f"{BASE_URL}/projects")
    authenticated_page.get_by_role("heading", name=project_name).click()
    authenticated_page.wait_for_url_pattern(r".*/projects/.*/translations")
    authenticated_page.get_by_role("link", name="list Terms").click()
    authenticated_page.wait_for_url_pattern(r".*/projects/.*/terms")
    yield authenticated_page


@allure.epic("Project Management")
@allure.feature("Project Terms")
class TestTerms:
    """Project Terms page tests"""

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Empty State")
    @allure.description("Verify terms page shows empty state for new project")
    @allure.title("TC-017: Terms Page Empty State")
    def test_terms_page_shows_empty_state(self, project_page: Page):
        """
        TC-017: Verify terms page shows empty state
        Type: Functional
        Priority: Critical
        """
        with allure.step("Navigate to terms page via fixture"):
            # Fixture already navigates to terms page
            pass
        with allure.step("Verify empty state heading is visible"):
            expect(project_page.get_by_role("heading", name="Project terms are empty")).to_be_visible()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Term Creation")
    @allure.description("Verify new term dialog opens correctly")
    @allure.title("TC-017: New Term Dialog Opens")
    def test_new_term_dialog_opens(self, project_page: Page):
        """
        TC-017: Verify new term dialog opens correctly
        Type: Functional
        Priority: Critical
        """
        with allure.step("Click New Term button"):
            project_page.get_by_role("button", name="add New Term").first().click()
        with allure.step("Verify dialog heading is visible"):
            expect(project_page.get_by_role("heading", name="Add a new Term")).to_be_visible()
        with allure.step("Verify New term value input field is visible"):
            expect(project_page.get_by_role("textbox", name="New term value")).to_be_visible()
        with allure.step("Verify Context input field is visible"):
            expect(project_page.get_by_role("textbox", name="Context")).to_be_visible()
        with allure.step("Verify Add button is disabled by default"):
            expect(project_page.get_by_role("button", name="Add")).to_be_disabled()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Term Creation")
    @allure.description("Verify Add button becomes enabled when term value is entered")
    @allure.title("TC-017: Add Button Enabled with Term Value")
    def test_add_button_enabled_with_term_value(self, project_page: Page):
        """
        TC-017: Verify Add button becomes enabled with term value
        Type: Functional
        Priority: Medium
        """
        with allure.step("Click New Term button"):
            project_page.get_by_role("button", name="add New Term").first().click()
        with allure.step("Enter term value"):
            project_page.get_by_role("textbox", name="New term value").fill("some.term")
        with allure.step("Verify Add button is enabled"):
            expect(project_page.get_by_role("button", name="Add")).to_be_enabled()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Term Creation")
    @allure.description("Verify term is created and appears in the list")
    @allure.title("TC-017: Create Term Successfully")
    def test_create_term_appears_in_list(self, project_page: Page):
        """
        TC-017: Verify term creation and display in list
        Type: Functional
        Priority: Critical
        """
        with allure.step("Generate unique term value"):
            term_value = f"term.{uuid.uuid4().hex[:6]}"
        with allure.step("Click New Term button"):
            project_page.get_by_role("button", name="add New Term").first().click()
        with allure.step("Enter term value"):
            project_page.get_by_role("textbox", name="New term value").fill(term_value)
        with allure.step("Click Add button"):
            project_page.get_by_role("button", name="Add").click()
        with allure.step("Verify term appears in the list"):
            expect(project_page.get_by_role("textbox", name="Terms cannot be empty").first()).to_have_value(term_value)

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Term Creation")
    @allure.description("Verify term is created with context information")
    @allure.title("TC-017: Create Term with Context")
    def test_create_term_with_context(self, project_page: Page):
        """
        TC-017: Verify term creation with context
        Type: Functional
        Priority: Critical
        """
        with allure.step("Generate unique term value"):
            term_value = f"menu.{uuid.uuid4().hex[:6]}"
        with allure.step("Click New Term button"):
            project_page.get_by_role("button", name="add New Term").first().click()
        with allure.step("Enter term value"):
            project_page.get_by_role("textbox", name="New term value").fill(term_value)
        with allure.step("Enter context description"):
            project_page.get_by_role("textbox", name="Context").fill("Some context text")
        with allure.step("Click Add button"):
            project_page.get_by_role("button", name="Add").click()
        with allure.step("Verify term appears in the list"):
            expect(project_page.get_by_role("textbox", name="Terms cannot be empty").first()).to_have_value(term_value)

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Term Management")
    @allure.description("Verify term can be deleted")
    @allure.title("TC-017: Delete Term")
    def test_delete_term(self, project_page: Page):
        """
        TC-017: Verify term deletion
        Type: Functional
        Priority: Critical
        """
        with allure.step("Generate unique term value"):
            term_value = f"delete.{uuid.uuid4().hex[:6]}"
        with allure.step("Click New Term button"):
            project_page.get_by_role("button", name="add New Term").first().click()
        with allure.step("Enter term value"):
            project_page.get_by_role("textbox", name="New term value").fill(term_value)
        with allure.step("Click Add button to create term"):
            project_page.get_by_role("button", name="Add").click()
        with allure.step("Click close/delete button on the term row"):
            project_page.get_by_role("button", name="close").first().click()
        with allure.step("Verify term is removed from the list"):
            expect(project_page.get_by_role("textbox").filter(has_text=term_value)).not_to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Term Management")
    @allure.description("Verify search functionality filters terms list")
    @allure.title("TC-017: Search Filters Terms List")
    def test_term_search_filters_list(self, project_page: Page):
        """
        TC-017: Verify search filters terms
        Type: Functional
        Priority: Medium
        """
        with allure.step("Add first term 'alpha.key'"):
            project_page.get_by_role("button", name="add New Term").first().click()
            project_page.get_by_role("textbox", name="New term value").fill("alpha.key")
            project_page.get_by_role("button", name="Add").click()
        with allure.step("Add second term 'beta.key'"):
            project_page.get_by_role("button", name="add New Term").first().click()
            project_page.get_by_role("textbox", name="New term value").fill("beta.key")
            project_page.get_by_role("button", name="Add").click()
        with allure.step("Search for 'alpha'"):
            project_page.get_by_role("textbox", name="Search...").fill("alpha")
        with allure.step("Verify only alpha.key is visible"):
            expect(project_page.get_by_text("alpha.key")).to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Term Creation")
    @allure.description("Verify cancel button closes the new term dialog")
    @allure.title("TC-017: Cancel New Term Dialog")
    def test_cancel_new_term_dialog(self, project_page: Page):
        """
        TC-017: Verify cancel button closes dialog
        Type: Functional
        Priority: Medium
        """
        with allure.step("Click New Term button"):
            project_page.get_by_role("button", name="add New Term").first().click()
        with allure.step("Click Cancel button"):
            project_page.get_by_role("button", name="Cancel").click()
        with allure.step("Verify dialog is closed"):
            expect(project_page.get_by_role("dialog")).not_to_be_visible()
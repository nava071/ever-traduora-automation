import pytest
import allure
import uuid
from playwright.sync_api import Page, expect

BASE_URL = "http://localhost:8081"


@pytest.fixture
def project_with_term(authenticated_page: Page):
    """Creates a project with one term and navigates to the Translations page."""
    project_name = f"Trans {uuid.uuid4().hex[:6]}"
    authenticated_page.goto(f"{BASE_URL}/projects")
    authenticated_page.get_by_role("button", name="add New Project").first().click()
    authenticated_page.get_by_role("textbox", name="Project Name").fill(project_name)
    authenticated_page.get_by_role("button", name="Create").click()
    authenticated_page.wait_for_url(f"{BASE_URL}/projects")
    authenticated_page.get_by_role("heading", name=project_name).click()
    authenticated_page.wait_for_url_pattern(r".*/projects/.*/translations")

    # Add a term
    authenticated_page.get_by_role("link", name="list Terms").click()
    authenticated_page.get_by_role("button", name="add New Term").first().click()
    authenticated_page.get_by_role("textbox", name="New term value").fill("menu.button.save")
    authenticated_page.get_by_role("textbox", name="Context").fill("Text for save button")
    authenticated_page.get_by_role("button", name="Add").click()

    # Go to translations
    authenticated_page.get_by_role("link", name="language Translations").click()
    authenticated_page.wait_for_url_pattern(r".*/projects/.*/translations$")
    yield authenticated_page


@allure.epic("Project Management")
@allure.feature("Project Translations")
class TestTranslations:
    """Project Translations page tests"""

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Empty State")
    @allure.description("Verify translations page shows empty state when no locales are added")
    @allure.title("TC-016: Translations Page Empty State")
    def test_translations_page_shows_empty_state(self, project_with_term: Page):
        """
        TC-016: Verify translations page shows empty state
        Type: Functional
        Priority: Critical
        """
        with allure.step("Navigate to translations page via fixture"):
            # Fixture already navigates to translations page
            pass
        with allure.step("Verify empty locale state heading is visible"):
            expect(project_with_term.get_by_role("heading", name="Project locales are empty")).to_be_visible()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Locale Management")
    @allure.description("Verify new locale dialog opens correctly")
    @allure.title("TC-016: New Locale Dialog Opens")
    def test_new_locale_dialog_opens(self, project_with_term: Page):
        """
        TC-016: Verify new locale dialog opens correctly
        Type: Functional
        Priority: Critical
        """
        with allure.step("Click New locale button"):
            project_with_term.get_by_role("button", name="add New locale").first().click()
        with allure.step("Verify dialog heading is visible"):
            expect(project_with_term.get_by_role("heading", name="Add project locale")).to_be_visible()
        with allure.step("Verify locale search input is visible"):
            expect(project_with_term.get_by_role("textbox", name="Search over 563 locales...")).to_be_visible()
        with allure.step("Verify Add selected button is disabled by default"):
            expect(project_with_term.get_by_role("button", name="Add selected")).to_be_disabled()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Locale Management")
    @allure.description("Verify selecting a locale enables the Add selected button")
    @allure.title("TC-016: Select Locale Enables Add Button")
    def test_select_locale_enables_add_button(self, project_with_term: Page):
        """
        TC-016: Verify selecting a locale enables Add selected button
        Type: Functional
        Priority: Medium
        """
        with allure.step("Click New locale button"):
            project_with_term.get_by_role("button", name="add New locale").first().click()
        with allure.step("Select en_AU locale from the list"):
            project_with_term.get_by_role("listitem").filter(has_text="en_AU").click()
        with allure.step("Verify Add selected button is enabled"):
            expect(project_with_term.get_by_role("button", name="Add selected")).to_be_enabled()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Locale Management")
    @allure.description("Verify adding a locale shows it in the translations list")
    @allure.title("TC-016: Add Locale Successfully")
    def test_add_locale_appears_in_list(self, project_with_term: Page):
        """
        TC-016: Verify adding locale shows it in the list
        Type: Functional
        Priority: Critical
        """
        with allure.step("Click New locale button"):
            project_with_term.get_by_role("button", name="add New locale").first().click()
        with allure.step("Select en_AU locale from the list"):
            project_with_term.get_by_role("listitem").filter(has_text="en_AU").click()
        with allure.step("Click Add selected button"):
            project_with_term.get_by_role("button", name="Add selected").click()
        with allure.step("Verify English Australia locale appears in the list"):
            expect(project_with_term.get_by_role("heading", name="English Australia")).to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Locale Management")
    @allure.description("Verify locale shows 0% progress before translations are added")
    @allure.title("TC-016: Locale Progress Shows Zero")
    def test_locale_progress_bar_shows_zero(self, project_with_term: Page):
        """
        TC-016: Verify locale progress shows 0% before translations
        Type: Functional
        Priority: Medium
        """
        with allure.step("Click New locale button"):
            project_with_term.get_by_role("button", name="add New locale").first().click()
        with allure.step("Select en_AU locale from the list"):
            project_with_term.get_by_role("listitem").filter(has_text="en_AU").click()
        with allure.step("Click Add selected button"):
            project_with_term.get_by_role("button", name="Add selected").click()
        with allure.step("Verify progress bar is visible"):
            expect(project_with_term.get_by_role("progressbar", name="progress bar")).to_be_visible()
        with allure.step("Verify 0% progress is displayed"):
            expect(project_with_term.get_by_text("0%")).to_be_visible()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Translation Editor")
    @allure.description("Verify clicking a locale opens the translation editor")
    @allure.title("TC-016: Click Locale Opens Translation Editor")
    def test_click_locale_opens_translation_editor(self, project_with_term: Page):
        """
        TC-016: Verify clicking locale opens translation editor
        Type: Functional
        Priority: Critical
        """
        with allure.step("Click New locale button"):
            project_with_term.get_by_role("button", name="add New locale").first().click()
        with allure.step("Select en_AU locale from the list"):
            project_with_term.get_by_role("listitem").filter(has_text="en_AU").click()
        with allure.step("Click Add selected button"):
            project_with_term.get_by_role("button", name="Add selected").click()
        with allure.step("Click on the locale name to open editor"):
            project_with_term.get_by_text("English Australia").click()
        with allure.step("Wait for navigation to locale-specific translation page"):
            project_with_term.wait_for_url_pattern(r".*/translations/en_AU")
        with allure.step("Verify term 'menu.button.save' is displayed"):
            expect(project_with_term.get_by_text("Term: menu.button.save")).to_be_visible()
        with allure.step("Verify term context is displayed"):
            expect(project_with_term.get_by_text("Context: Text for save button")).to_be_visible()
        with allure.step("Verify translation input for untranslated term is visible"):
            expect(project_with_term.get_by_role("textbox", name="Not translated yet")).to_be_visible()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Translation Editor")
    @allure.description("Verify entering a translation value saves correctly")
    @allure.title("TC-016: Enter and Save Translation Value")
    def test_enter_translation_value(self, project_with_term: Page):
        """
        TC-016: Verify entering and saving translation value
        Type: Functional
        Priority: Critical
        """
        with allure.step("Click New locale button"):
            project_with_term.get_by_role("button", name="add New locale").first().click()
        with allure.step("Select en_AU locale from the list"):
            project_with_term.get_by_role("listitem").filter(has_text="en_AU").click()
        with allure.step("Click Add selected button"):
            project_with_term.get_by_role("button", name="Add selected").click()
        with allure.step("Click on the locale name to open editor"):
            project_with_term.get_by_text("English Australia").click()
        with allure.step("Wait for navigation to locale-specific translation page"):
            project_with_term.wait_for_url_pattern(r".*/translations/en_AU")
        with allure.step("Enter translation value 'Save'"):
            translation_box = project_with_term.get_by_role("textbox", name="Not translated yet")
            translation_box.fill("Save")
        with allure.step("Tab out to trigger save"):
            translation_box.press("Tab")
        with allure.step("Verify translation was saved (placeholder no longer says 'Not translated yet')"):
            expect(project_with_term.get_by_role("textbox").first()).to_have_value("Save")

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Locale Management")
    @allure.description("Verify cancel button closes the new locale dialog")
    @allure.title("TC-016: Cancel New Locale Dialog")
    def test_cancel_new_locale_dialog(self, project_with_term: Page):
        """
        TC-016: Verify cancel button closes dialog
        Type: Functional
        Priority: Medium
        """
        with allure.step("Click New locale button"):
            project_with_term.get_by_role("button", name="add New locale").first().click()
        with allure.step("Click Cancel button"):
            project_with_term.get_by_role("button", name="Cancel").click()
        with allure.step("Verify dialog is closed"):
            expect(project_with_term.get_by_role("dialog")).not_to_be_visible()
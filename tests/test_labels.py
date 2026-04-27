import pytest
import allure
import uuid
from playwright.sync_api import Page, expect

BASE_URL = "http://localhost:8081"


@pytest.fixture
def labels_page(authenticated_page: Page):
    """Creates a project and navigates to its Labels page."""
    project_name = f"Labels {uuid.uuid4().hex[:6]}"
    authenticated_page.goto(f"{BASE_URL}/projects")
    authenticated_page.get_by_role("button", name="add New Project").first().click()
    authenticated_page.get_by_role("textbox", name="Project Name").fill(project_name)
    authenticated_page.get_by_role("button", name="Create").click()
    authenticated_page.wait_for_url(f"{BASE_URL}/projects")
    authenticated_page.get_by_role("heading", name=project_name).click()
    authenticated_page.wait_for_url_pattern(r".*/projects/.*/translations")
    authenticated_page.get_by_role("link", name="label Labels").click()
    authenticated_page.wait_for_url_pattern(r".*/projects/.*/labels")
    yield authenticated_page


@allure.epic("Project Management")
@allure.feature("Project Labels")
class TestLabels:
    """Project Labels page tests"""

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Empty State")
    @allure.description("Verify labels page shows empty state for new project")
    @allure.title("TC-018: Labels Page Empty State")
    def test_labels_page_shows_empty_state(self, labels_page: Page):
        """
        TC-018: Verify labels page shows empty state
        Type: Functional
        Priority: Critical
        """
        with allure.step("Navigate to labels page via fixture"):
            # Fixture already navigates to labels page
            pass
        with allure.step("Verify empty state heading is visible"):
            expect(labels_page.get_by_role("heading", name="Project labels are empty")).to_be_visible()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Label Creation")
    @allure.description("Verify new label dialog opens correctly")
    @allure.title("TC-018: New Label Dialog Opens")
    def test_new_label_dialog_opens(self, labels_page: Page):
        """
        TC-018: Verify new label dialog opens correctly
        Type: Functional
        Priority: Critical
        """
        with allure.step("Click New Label button"):
            labels_page.get_by_role("button", name="add New Label").first().click()
        with allure.step("Verify dialog heading is visible"):
            expect(labels_page.get_by_role("heading", name="Create a new Label")).to_be_visible()
        with allure.step("Verify Label name input field is visible"):
            expect(labels_page.get_by_role("textbox", name="Label name")).to_be_visible()
        with allure.step("Verify Label color input field is visible"):
            expect(labels_page.get_by_role("textbox", name="Label color")).to_be_visible()
        with allure.step("Verify Preview text is visible"):
            expect(labels_page.get_by_text("Preview")).to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Label Creation")
    @allure.description("Verify label dialog has default name value")
    @allure.title("TC-018: Label Dialog Default Name")
    def test_label_dialog_has_default_name(self, labels_page: Page):
        """
        TC-018: Verify label dialog has default name
        Type: Functional
        Priority: Medium
        """
        with allure.step("Click New Label button"):
            labels_page.get_by_role("button", name="add New Label").first().click()
        with allure.step("Verify default label name is 'Example label'"):
            expect(labels_page.get_by_role("textbox", name="Label name")).to_have_value("Example label")

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Label Creation")
    @allure.description("Verify label dialog has default color value")
    @allure.title("TC-018: Label Dialog Default Color")
    def test_label_dialog_has_default_color(self, labels_page: Page):
        """
        TC-018: Verify label dialog has default color
        Type: Functional
        Priority: Medium
        """
        with allure.step("Click New Label button"):
            labels_page.get_by_role("button", name="add New Label").first().click()
        with allure.step("Get the default color value"):
            color_value = labels_page.get_by_role("textbox", name="Label color").input_value()
        with allure.step("Verify color is a valid HEX value"):
            assert color_value.startswith("#"), f"Expected HEX color, got: {color_value}"

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("Label Creation")
    @allure.description("Verify label is created and appears in the list")
    @allure.title("TC-018: Create Label Successfully")
    def test_create_label_appears_in_list(self, labels_page: Page):
        """
        TC-018: Verify label creation and display in list
        Type: Functional
        Priority: Critical
        """
        with allure.step("Generate unique label name"):
            label_name = f"Label {uuid.uuid4().hex[:6]}"
        with allure.step("Click New Label button"):
            labels_page.get_by_role("button", name="add New Label").first().click()
        with allure.step("Enter label name"):
            labels_page.get_by_role("textbox", name="Label name").fill(label_name)
        with allure.step("Click Create button"):
            labels_page.get_by_role("button", name="Create").click()
        with allure.step("Verify label appears in the list"):
            expect(labels_page.get_by_text(label_name)).to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Label Creation")
    @allure.description("Verify cancel button closes the new label dialog")
    @allure.title("TC-018: Cancel New Label Dialog")
    def test_cancel_label_dialog(self, labels_page: Page):
        """
        TC-018: Verify cancel button closes dialog
        Type: Functional
        Priority: Medium
        """
        with allure.step("Click New Label button"):
            labels_page.get_by_role("button", name="add New Label").first().click()
        with allure.step("Click Cancel button"):
            labels_page.get_by_role("button", name="Cancel").click()
        with allure.step("Verify dialog is closed"):
            expect(labels_page.get_by_role("dialog")).not_to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Label Creation")
    @allure.description("Verify close button closes the new label dialog")
    @allure.title("TC-018: Close New Label Dialog")
    def test_close_label_dialog(self, labels_page: Page):
        """
        TC-018: Verify close button closes dialog
        Type: Functional
        Priority: Medium
        """
        with allure.step("Click New Label button"):
            labels_page.get_by_role("button", name="add New Label").first().click()
        with allure.step("Click Close button"):
            labels_page.get_by_role("button", name="Close").click()
        with allure.step("Verify dialog is closed"):
            expect(labels_page.get_by_role("dialog")).not_to_be_visible()

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story("Label Creation")
    @allure.description("Verify randomize color button changes the color value")
    @allure.title("TC-018: Randomize Label Color")
    def test_randomize_color_button_changes_color(self, labels_page: Page):
        """
        TC-018: Verify randomize color button changes color
        Type: Functional
        Priority: Medium
        """
        with allure.step("Click New Label button"):
            labels_page.get_by_role("button", name="add New Label").first().click()
        with allure.step("Get the initial color value"):
            color_before = labels_page.get_by_role("textbox", name="Label color").input_value()
        with allure.step("Click randomize color button"):
            labels_page.get_by_role("button", name="autorenew").click()
        with allure.step("Get the new color value"):
            color_after = labels_page.get_by_role("textbox", name="Label color").input_value()
        with allure.step("Verify color has changed"):
            assert color_before != color_after, "Color should change after clicking randomize"
"""
Ever Traduora - Page Object Model
Projects Page: Projects dashboard page elements and actions

Page objects contain only locators and actions.
Tests use Playwright's built-in `expect` for assertions.
"""
from playwright.sync_api import Page
from pages.base_page import BasePage
from pages.nav_bar import NavBar


class ProjectsPage(BasePage):
    """Page object for the Projects dashboard page"""

    # === Locators (Single Source of Truth) ===
    LOCATORS = {
        "new_project_button": 'button:has-text("New Project")',
        "project_card": '.project-card',
        "empty_state": 'text="No projects"',
        "logout_button": 'button:has-text("Logout")',
    }

    # === Page URLs ===
    URL = "/projects"

    def __init__(self, page: Page, base_url: str = ""):
        super().__init__(page, base_url)
        self.nav_bar = NavBar(page, base_url)
        # Pre-resolve locators
        self.new_project_button = self.page.locator(self.LOCATORS["new_project_button"])
        self.logout_button = self.page.locator(self.LOCATORS["logout_button"])

    # === Navigation ===
    def goto(self):
        """Navigate to projects page"""
        self.navigate_to(self.URL)

    # === Actions ===
    def click_new_project(self):
        """Click New Project button"""
        self.click(self.LOCATORS["new_project_button"])

    def logout(self):
        """Logout from the application via nav bar"""
        self.nav_bar.logout()

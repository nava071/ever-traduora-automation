"""
Ever Traduora - Page Object Model
"""
from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.projects_page import ProjectsPage
from pages.account_settings_page import AccountSettingsPage
from pages.nav_bar import NavBar

__all__ = [
    "BasePage",
    "LoginPage",
    "SignupPage",
    "ForgotPasswordPage",
    "ProjectsPage",
    "AccountSettingsPage",
    "NavBar",
]
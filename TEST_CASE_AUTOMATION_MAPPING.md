# Test Case to Automation Test Mapping

> **Project:** Ever Traduora Automation  
> **Document Type:** Test Case - Automation Test Mapping  
> **Generated:** 2026-04-06  
> **Last Updated:** 2026-04-06

---

## Summary Statistics

- **Total Test Cases:** 67
- **Total Automated Tests:** 67
- **Coverage:** 100%

---

## 1. Authentication Module

### 1.1 Login Tests (test_login.py)

| TC ID | Test Case Name | Automation Test Function | Class | Allure Title | Severity | Tags |
|-------|---------------|-------------------------|-------|--------------|----------|------|
| TC-001 | Login Page UI Elements Verification | `test_login_page_ui_elements` | TestLoginPage | TC-001: Login Page UI Elements | Critical | @smoke, @regression |
| TC-002 | Successful Login with Valid Credentials | `test_login_with_valid_credentials` | TestLoginPage | TC-002: Login with Valid Credentials | Critical | @smoke, @regression |
| TC-003 | Failed Login with Invalid Credentials | `test_login_with_invalid_credentials` | TestLoginPage | TC-003: Login with Invalid Credentials | Normal | @smoke, @regression |
| TC-004 | Login Form Validation with Empty Fields | `test_login_with_empty_form` | TestLoginPage | TC-004: Login with Empty Form | Normal | @smoke, @regression |
| TC-005 | Login Page Renders with Required Fields | `test_login_navigate_to_signup` | TestLoginPage | TC-005: Navigate to Signup from Login | Normal | @smoke, @regression |
| TC-006 | Navigate to Forgot Password from Login | `test_login_navigate_to_forgot_password` | TestLoginPage | TC-006: Navigate to Forgot Password from Login | Normal | @smoke, @regression |
| TC-007 | Logout and Session Clearance | `test_logout_functionality` | TestUserAuthentication | TC-007: Logout Functionality | Critical | @smoke, @auth |
| TC-008 | Protected Routes Redirect Unauthenticated Users | `test_protected_route_without_auth` | TestUserAuthentication | TC-008: Protected Routes Redirect | Critical | @smoke, @auth |

### 1.2 Auth Tests (test_auth.py)

| TC ID | Test Case Name | Automation Test Function | Class | Allure Title | Severity | Tags |
|-------|---------------|-------------------------|-------|--------------|----------|------|
| TC-009 | Signup Page UI Elements Verification | `test_signup_page_renders` | TestSignup | TC-008: Signup Page UI Elements | Critical | - |
| TC-010 | Signup Button Enabled State After Form Completion | `test_signup_button_enabled_when_form_filled` | TestSignup | TC-010: Signup Button Enabled When Form Filled | Normal | - |
| TC-011 | Successful Signup Redirects to Projects Page | `test_signup_redirects_to_projects` | TestSignup | TC-011: Signup Redirects to Projects | Critical | - |
| TC-015 | Login Page Renders with Required Fields | `test_login_page_renders` | TestLogin | TC-005: Login Page UI Elements | Critical | - |
| TC-016 | Login Button Enabled State After Form Completion | `test_login_button_enabled_when_form_filled` | TestLogin | TC-006: Login Button Enabled When Form Filled | Normal | - |
| TC-017 | Login Error Message for Invalid Credentials | `test_login_invalid_credentials_shows_error` | TestLogin | TC-007: Login Invalid Credentials Shows Error | Critical | - |
| TC-018 | Successful Login Redirects to Projects Page | `test_login_valid_credentials_redirects_to_projects` | TestLogin | TC-008: Login With Valid Credentials Redirects | Critical | - |
| TC-019 | Forgot Password Link Visibility | `test_forgot_password_link_visible` | TestLogin | TC-015: Forgot Password Link Visible | Normal | - |
| TC-020 | Forgot Password Link Navigation | `test_forgot_password_link_navigates` | TestLogin | TC-016: Forgot Password Link Navigation | Normal | - |

---

## 2. User Management Module

### 2.1 Account Settings Tests (test_account_settings.py)

| TC ID | Test Case Name | Automation Test Function | Class | Allure Title | Severity | Tags |
|-------|---------------|-------------------------|-------|--------------|----------|------|
| TC-021 | Navigate to Account Settings from Navigation Menu | `test_account_settings_accessible_from_nav` | TestAccountSettings | Navigate to Account Settings from Menu | Critical | - |
| TC-022 | Account Settings Profile Information Display | `test_account_settings_shows_profile` | TestAccountSettings | Profile Information Display | Critical | - |
| TC-023 | Save Changes Button Disabled Without Edits | `test_save_changes_disabled_without_edits` | TestAccountSettings | Save Changes Button Disabled State | Normal | - |
| TC-024 | Save Changes Button Enabled After Name Edit | `test_save_changes_enabled_after_editing_name` | TestAccountSettings | Save Changes Button Enabled After Edit | Normal | - |
| TC-025 | Change Password Section Display | `test_change_password_section_visible` | TestAccountSettings | Change Password Section Visibility | Normal | - |
| TC-026 | Delete Account Button Visibility | `test_delete_account_button_visible` | TestAccountSettings | Delete Account Button Visibility | Minor | - |
| TC-027 | User Menu Logout and Account Settings Options | `test_nav_user_menu_shows_logout_option` | TestAccountSettings | User Menu Logout Option | Normal | - |

---

## 3. Project Management Module

### 3.1 Projects Tests (test_projects.py)

| TC ID | Test Case Name | Automation Test Function | Class | Allure Title | Severity | Tags |
|-------|---------------|-------------------------|-------|--------------|----------|------|
| TC-025 | Projects Dashboard Empty State Display | `test_projects_page_shows_empty_state` | TestProjects | TC-014: Projects Dashboard Empty State | Critical | - |
| TC-026 | New Project Button Visibility | `test_new_project_button_visible` | TestProjects | TC-015: New Project Button Visibility | Critical | - |
| TC-027 | Create Project Dialog Display | `test_create_project_dialog_opens` | TestProjects | TC-015: Create Project Dialog Opens | Critical | - |
| TC-028 | Create Project Button Enabled State | `test_create_project_button_enabled_with_name` | TestProjects | TC-015: Create Button Enabled on Name Entry | Normal | - |
| TC-029 | Create New Project and Verify in List | `test_create_project_appears_in_list` | TestProjects | TC-015: Create Project Successfully | Critical | - |
| TC-030 | Cancel Create Project Dialog | `test_create_project_cancel_closes_dialog` | TestProjects | TC-015: Cancel Create Project Dialog | Normal | - |
| TC-031 | Project Card Displays Statistics | `test_project_shows_stats` | TestProjects | TC-014: Project Shows Stats | Normal | - |
| TC-032 | Navigate to Translations Page from Project | `test_click_project_navigates_to_translations` | TestProjects | TC-016: Click Project Navigates to Translations | Critical | - |

### 3.2 Project Settings Tests (test_project_settings.py)

| TC ID | Test Case Name | Automation Test Function | Class | Allure Title | Severity | Tags |
|-------|---------------|-------------------------|-------|--------------|----------|------|
| TC-033 | Project Settings Page Displays Project Details | `test_settings_page_shows_project_details` | TestProjectSettings | TC-023: Settings Page Shows Project Details | Critical | - |
| TC-034 | Project Settings Displays Plan Information | `test_settings_shows_plan_info` | TestProjectSettings | TC-023: Settings Shows Plan Info | Normal | - |
| TC-035 | Save Project Name Changes | `test_save_changes_updates_project_name` | TestProjectSettings | TC-023: Save Changes Updates Project Name | Critical | - |
| TC-036 | Cancel Button Reverts Project Name Changes | `test_cancel_reverts_changes` | TestProjectSettings | TC-023: Cancel Reverts Changes | Normal | - |
| TC-037 | Delete Project Button Visibility | `test_delete_project_button_visible` | TestProjectSettings | TC-024: Delete Project Button Visible | Critical | - |

### 3.3 Project Terms Tests (test_terms.py)

| TC ID | Test Case Name | Automation Test Function | Class | Allure Title | Severity | Tags |
|-------|---------------|-------------------------|-------|--------------|----------|------|
| TC-038 | Terms Page Empty State Display | `test_terms_page_shows_empty_state` | TestTerms | TC-017: Terms Page Empty State | Critical | - |
| TC-039 | New Term Dialog Display | `test_new_term_dialog_opens` | TestTerms | TC-017: New Term Dialog Opens | Critical | - |
| TC-040 | Add Term Button Enabled State | `test_add_button_enabled_with_term_value` | TestTerms | TC-017: Add Button Enabled with Term Value | Normal | - |
| TC-041 | Create New Term and Verify in List | `test_create_term_appears_in_list` | TestTerms | TC-017: Create Term Successfully | Critical | - |
| TC-042 | Create Term with Context Information | `test_create_term_with_context` | TestTerms | TC-017: Create Term with Context | Critical | - |
| TC-043 | Delete Existing Term | `test_delete_term` | TestTerms | TC-017: Delete Term | Critical | - |
| TC-044 | Term Search Functionality | `test_term_search_filters_list` | TestTerms | TC-017: Search Filters Terms List | Normal | - |
| TC-045 | Cancel New Term Dialog | `test_cancel_new_term_dialog` | TestTerms | TC-017: Cancel New Term Dialog | Normal | - |

### 3.4 Project Labels Tests (test_labels.py)

| TC ID | Test Case Name | Automation Test Function | Class | Allure Title | Severity | Tags |
|-------|---------------|-------------------------|-------|--------------|----------|------|
| TC-046 | Labels Page Empty State Display | `test_labels_page_shows_empty_state` | TestLabels | TC-018: Labels Page Empty State | Critical | - |
| TC-047 | New Label Dialog Display | `test_new_label_dialog_opens` | TestLabels | TC-018: New Label Dialog Opens | Critical | - |
| TC-048 | Label Dialog Default Name Value | `test_label_dialog_has_default_name` | TestLabels | TC-018: Label Dialog Default Name | Normal | - |
| TC-049 | Label Dialog Default Color Value | `test_label_dialog_has_default_color` | TestLabels | TC-018: Label Dialog Default Color | Normal | - |
| TC-050 | Create New Label and Verify in List | `test_create_label_appears_in_list` | TestLabels | TC-018: Create Label Successfully | Critical | - |
| TC-051 | Cancel New Label Dialog | `test_cancel_label_dialog` | TestLabels | TC-018: Cancel New Label Dialog | Normal | - |
| TC-052 | Close New Label Dialog via Close Button | `test_close_label_dialog` | TestLabels | TC-018: Close New Label Dialog | Normal | - |
| TC-053 | Randomize Label Color Button Functionality | `test_randomize_color_button_changes_color` | TestLabels | TC-018: Randomize Label Color | Normal | - |

### 3.5 Project Team Tests (test_team.py)

| TC ID | Test Case Name | Automation Test Function | Class | Allure Title | Severity | Tags |
|-------|---------------|-------------------------|-------|--------------|----------|------|
| TC-054 | Team Page Displays Current User | `test_team_page_shows_current_user` | TestTeam | TC-019: Team Page Shows Current User | Critical | - |
| TC-055 | Current User Has Admin Role | `test_current_user_has_admin_role` | TestTeam | TC-019: Current User Admin Role | Critical | - |
| TC-056 | Add Team Member Button Visibility | `test_add_team_member_button_visible` | TestTeam | TC-019: Add Team Member Button Visible | Normal | - |

### 3.6 Project Translations Tests (test_translations.py)

| TC ID | Test Case Name | Automation Test Function | Class | Allure Title | Severity | Tags |
|-------|---------------|-------------------------|-------|--------------|----------|------|
| TC-057 | Translations Page Empty Locale State | `test_translations_page_shows_empty_state` | TestTranslations | TC-016: Translations Page Empty State | Critical | - |
| TC-058 | New Locale Dialog Display | `test_new_locale_dialog_opens` | TestTranslations | TC-016: New Locale Dialog Opens | Critical | - |
| TC-059 | Select Locale Enables Add Selected Button | `test_select_locale_enables_add_button` | TestTranslations | TC-016: Select Locale Enables Add Button | Normal | - |
| TC-060 | Add New Locale and Verify in List | `test_add_locale_appears_in_list` | TestTranslations | TC-016: Add Locale Successfully | Critical | - |
| TC-061 | Locale Progress Bar Shows Zero Percent | `test_locale_progress_bar_shows_zero` | TestTranslations | TC-016: Locale Progress Shows Zero | Normal | - |
| TC-062 | Open Translation Editor from Locale | `test_click_locale_opens_translation_editor` | TestTranslations | TC-016: Click Locale Opens Translation Editor | Critical | - |
| TC-063 | Enter and Save Translation Value | `test_enter_translation_value` | TestTranslations | TC-016: Enter and Save Translation Value | Critical | - |
| TC-064 | Cancel New Locale Dialog | `test_cancel_new_locale_dialog` | TestTranslations | TC-016: Cancel New Locale Dialog | Normal | - |

### 3.7 Project API Keys Tests (test_api_keys.py)

| TC ID | Test Case Name | Automation Test Function | Class | Allure Title | Severity | Tags |
|-------|---------------|-------------------------|-------|--------------|----------|------|
| TC-065 | API Keys Page Empty State Display | `test_api_keys_page_shows_empty_state` | TestApiKeys | TC-020: API Keys Page Empty State | Critical | - |
| TC-066 | Add API Client Button Visibility | `test_add_api_client_button_visible` | TestApiKeys | TC-020: Add API Client Button Visible | Critical | - |
| TC-067 | API Keys Page Heading Display | `test_api_keys_page_heading` | TestApiKeys | TC-020: API Keys Page Heading | Critical | - |

---

## Test Coverage Summary

| Module | Test Cases | Automated Tests | Coverage |
|--------|-----------|-----------------|----------|
| Authentication - Login | 8 | 8 | 100% |
| Authentication - Signup | 4 | 4 | 100% |
| Authentication - Forgot Password | 4 | 4 | 100% |
| Authentication - Logout & Session | 2 | 2 | 100% |
| User Management - Account Settings | 7 | 7 | 100% |
| Project Management - Projects | 8 | 8 | 100% |
| Project Management - Settings | 5 | 5 | 100% |
| Project Management - Terms | 8 | 8 | 100% |
| Project Management - Labels | 8 | 8 | 100% |
| Project Management - Team | 3 | 3 | 100% |
| Project Management - Translations | 8 | 8 | 100% |
| Project Management - API Keys | 3 | 3 | 100% |
| **Total** | **67** | **67** | **100%** |

## Test Files Overview

| Test File | Classes | Test Methods |
|-----------|---------|--------------|
| tests/test_login.py | 2 | 8 |
| tests/test_auth.py | 2 | 9 |
| tests/test_account_settings.py | 1 | 7 |
| tests/test_projects.py | 1 | 8 |
| tests/test_project_settings.py | 1 | 5 |
| tests/test_terms.py | 1 | 8 |
| tests/test_labels.py | 1 | 8 |
| tests/test_team.py | 1 | 3 |
| tests/test_translations.py | 1 | 8 |
| tests/test_api_keys.py | 1 | 3 |

## Automation Framework Details

- **Framework:** pytest + Playwright
- **Design Pattern:** Page Object Model (POM)
- **Reporting:** Allure + pytest-html
- **Logging:** Custom logger with rotation
- **Screenshot:** Auto-capture on failure

## How to Run Tests

### Run All Tests
```bash
pytest tests/ -v --alluredir=reports/allure-results
```

### Run by Module
```bash
# Authentication tests
pytest tests/test_login.py -v
pytest tests/test_auth.py -v

# Project management tests
pytest tests/test_projects.py -v
pytest tests/test_terms.py -v
```

### Generate Allure Report
```bash
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

---

*Document generated from Ever Traduora Automation test suite*
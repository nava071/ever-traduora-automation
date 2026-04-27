# Automated Test Cases - ISTQB Format

> **Project:** Ever Traduora Automation  
> **Source:** Automated Tests (pytest + Playwright)  
> **Total Test Cases:** 69  
> **Generated:** 2026-04-06

---

## 1. Authentication Module

### 1.1 Login Tests (test_login.py)

#### TC-001: Login Page UI Elements
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-001 |
| **Test Name** | Login Page UI Elements Verification |
| **Module** | Authentication - Login |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running and accessible<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to login page<br>2. Verify email input field is visible<br>3. Verify password input field is visible<br>4. Verify submit button is visible<br>5. Verify email placeholder text is "Email"<br>6. Verify password placeholder text is "Password" |
| **Test Data** | N/A |
| **Expected Result** | All login form elements (email input, password input, submit button) are visible with correct placeholder text |
| **Automation** | `test_login_page_ui_elements` in `TestLoginPage` |

#### TC-002: Login with Valid Credentials
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-002 |
| **Test Name** | Successful Login with Valid Credentials |
| **Module** | Authentication - Login |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. Valid admin credentials exist |
| **Test Steps** | 1. Navigate to login page<br>2. Enter valid admin email<br>3. Enter valid admin password<br>4. Click Sign in button<br>5. Verify redirect to /projects page |
| **Test Data** | Email: Admin email from environment<br>Password: Admin password from environment |
| **Expected Result** | User is successfully logged in and redirected to the /projects page |
| **Automation** | `test_login_with_valid_credentials` in `TestLoginPage` |

#### TC-003: Login with Invalid Credentials
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-003 |
| **Test Name** | Failed Login with Invalid Credentials |
| **Module** | Authentication - Login |
| **Priority** | High |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to login page<br>2. Enter invalid email (invalid@example.com)<br>3. Enter invalid password (wrongpassword)<br>4. Click Sign in button<br>5. Verify user stays on login page |
| **Test Data** | Email: invalid@example.com<br>Password: wrongpassword |
| **Expected Result** | User remains on the login page |
| **Automation** | `test_login_with_invalid_credentials` in `TestLoginPage` |

#### TC-004: Login with Empty Form
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-004 |
| **Test Name** | Login Form Validation with Empty Fields |
| **Module** | Authentication - Login |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to login page<br>2. Click Sign in button without entering any data<br>3. Verify user stays on login page |
| **Test Data** | N/A |
| **Expected Result** | User remains on the login page; form validation prevents submission |
| **Automation** | `test_login_with_empty_form` in `TestLoginPage` |

#### TC-005: Navigate to Signup from Login
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-005 |
| **Test Name** | Navigate to Signup from Login Page |
| **Module** | Authentication - Login |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to login page<br>2. Click Sign up link<br>3. Verify signup page loads (name input visible) |
| **Test Data** | N/A |
| **Expected Result** | User is navigated to the signup page |
| **Automation** | `test_login_navigate_to_signup` in `TestLoginPage` |

#### TC-006: Navigate to Forgot Password from Login
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-006 |
| **Test Name** | Navigate to Forgot Password from Login |
| **Module** | Authentication - Login |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to login page<br>2. Click Forgot your password? link<br>3. Verify forgot password page loads (email input visible) |
| **Test Data** | N/A |
| **Expected Result** | User is navigated to the forgot password page |
| **Automation** | `test_login_navigate_to_forgot_password` in `TestLoginPage` |

#### TC-007: Logout Functionality
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-007 |
| **Test Name** | Logout and Session Clearance |
| **Module** | Authentication - Session Management |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. Valid admin credentials exist |
| **Test Steps** | 1. Login with valid admin credentials<br>2. Verify redirect to /projects page<br>3. Logout via navigation menu<br>4. Verify redirect to /login page<br>5. Navigate to /projects page directly<br>6. Verify redirect back to /login page |
| **Test Data** | Email: Admin email from environment<br>Password: Admin password from environment |
| **Expected Result** | User is logged out, redirected to login page, and protected routes are inaccessible |
| **Automation** | `test_logout_functionality` in `TestUserAuthentication` |

#### TC-008: Protected Routes Redirect
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-008 |
| **Test Name** | Protected Routes Redirect Unauthenticated Users |
| **Module** | Authentication - Session Management |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate directly to /projects page URL<br>2. Verify redirect to /login page |
| **Test Data** | N/A |
| **Expected Result** | User is redirected to the login page when attempting to access protected routes |
| **Automation** | `test_protected_route_without_auth` in `TestUserAuthentication` |

### 1.2 Signup Tests (test_auth.py - TestSignup)

#### TC-009: Signup Page UI Elements
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-009 |
| **Test Name** | Signup Page UI Elements Verification |
| **Module** | Authentication - Signup |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to signup page<br>2. Verify "Create an account" heading is visible<br>3. Verify Name input field is visible<br>4. Verify Email Address input field is visible<br>5. Verify Password input field is visible<br>6. Verify "Get started" button is disabled by default |
| **Test Data** | N/A |
| **Expected Result** | All signup page elements are visible and the Get started button is disabled until form is filled |
| **Automation** | `test_signup_page_renders` in `TestSignup` |

#### TC-010: Signup Button Enabled When Form Filled
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-010 |
| **Test Name** | Signup Button Enabled State After Form Completion |
| **Module** | Authentication - Signup |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to signup page<br>2. Enter "New User" in Name field<br>3. Enter "newuser@example.com" in Email Address field<br>4. Enter "Password123!" in Password field<br>5. Verify "Get started" button is enabled |
| **Test Data** | Name: New User<br>Email: newuser@example.com<br>Password: Password123! |
| **Expected Result** | The Get started button becomes enabled after all fields are filled |
| **Automation** | `test_signup_button_enabled_when_form_filled` in `TestSignup` |

#### TC-011: Signup Redirects to Projects
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-011 |
| **Test Name** | Successful Signup Redirects to Projects Page |
| **Module** | Authentication - Signup |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Generate unique email for signup<br>2. Navigate to signup page<br>3. Enter "Test User" in Name field<br>4. Enter unique email in Email Address field<br>5. Enter "Password123!" in Password field<br>6. Click "Get started" button<br>7. Wait for redirect to /projects page<br>8. Verify "Projects" heading is visible |
| **Test Data** | Name: Test User<br>Email: user_{uuid}@example.com<br>Password: Password123! |
| **Expected Result** | User is redirected to /projects page and the Projects heading is visible |
| **Automation** | `test_signup_redirects_to_projects` in `TestSignup` |

#### TC-012: Signup Link from Login
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-012 |
| **Test Name** | Navigate to Signup from Login Page |
| **Module** | Authentication - Signup |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to login page<br>2. Click "Sign up" link<br>3. Verify navigated to /signup page |
| **Test Data** | N/A |
| **Expected Result** | User is navigated to the signup page |
| **Automation** | `test_signup_link_from_login` in `TestSignup` |

### 1.3 Login Tests (test_auth.py - TestLogin)

#### TC-013: Login Page UI Elements (Direct)
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-013 |
| **Test Name** | Login Page Renders with Required Fields |
| **Module** | Authentication - Login |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to login page<br>2. Verify "Sign in" heading is visible<br>3. Verify "Email address" input field is visible<br>4. Verify "Password" input field is visible<br>5. Verify "Sign in" button is disabled by default |
| **Test Data** | N/A |
| **Expected Result** | All login page elements are visible and the Sign in button is disabled until form is filled |
| **Automation** | `test_login_page_renders` in `TestLogin` |

#### TC-014: Login Button Enabled When Form Filled
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-014 |
| **Test Name** | Login Button Enabled State After Form Completion |
| **Module** | Authentication - Login |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to login page<br>2. Enter "user@example.com" in Email address field<br>3. Enter "password" in Password field<br>4. Verify "Sign in" button is enabled |
| **Test Data** | Email: user@example.com<br>Password: password |
| **Expected Result** | The Sign in button becomes enabled after both email and password fields are filled |
| **Automation** | `test_login_button_enabled_when_form_filled` in `TestLogin` |

#### TC-015: Login Invalid Credentials Shows Error
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-015 |
| **Test Name** | Login Error Message for Invalid Credentials |
| **Module** | Authentication - Login |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to login page<br>2. Enter "wrong@example.com" in Email address field<br>3. Enter "wrongpassword" in Password field<br>4. Click "Sign in" button<br>5. Verify error message "Error, unauthorized." is displayed |
| **Test Data** | Email: wrong@example.com<br>Password: wrongpassword |
| **Expected Result** | Error message "Error, unauthorized." is displayed to the user |
| **Automation** | `test_login_invalid_credentials_shows_error` in `TestLogin` |

#### TC-016: Login With Valid Credentials Redirects
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-016 |
| **Test Name** | Successful Login Redirects to Projects Page |
| **Module** | Authentication - Login |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. Valid user credentials exist |
| **Test Steps** | 1. Navigate to login page<br>2. Enter "testuser@example.com" in Email address field<br>3. Enter "Password123!" in Password field<br>4. Click "Sign in" button<br>5. Wait for redirect to /projects page<br>6. Verify "Projects" heading is visible |
| **Test Data** | Email: testuser@example.com<br>Password: Password123! |
| **Expected Result** | User is redirected to /projects page and the Projects heading is visible |
| **Automation** | `test_login_valid_credentials_redirects_to_projects` in `TestLogin` |

#### TC-017: Forgot Password Link Visible
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-017 |
| **Test Name** | Forgot Password Link Visibility |
| **Module** | Authentication - Login |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to login page<br>2. Verify "Forgot your password?" link is visible |
| **Test Data** | N/A |
| **Expected Result** | The "Forgot your password?" link is visible on the login page |
| **Automation** | `test_forgot_password_link_visible` in `TestLogin` |

#### TC-018: Forgot Password Link Navigation
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-018 |
| **Test Name** | Forgot Password Link Navigation |
| **Module** | Authentication - Login |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to login page<br>2. Click "Forgot your password?" link<br>3. Verify navigated to /forgot-password page |
| **Test Data** | N/A |
| **Expected Result** | User is navigated to the forgot password page |
| **Automation** | `test_forgot_password_link_navigates` in `TestLogin` |

### 1.4 Logout Tests (test_auth.py - TestLogout)

#### TC-019: Logout Functionality (Direct)
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-019 |
| **Test Name** | Logout Redirects to Login Page |
| **Module** | Authentication - Logout |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. Valid user credentials exist |
| **Test Steps** | 1. Navigate to login page<br>2. Enter "testuser@example.com" in Email address field<br>3. Enter "Password123!" in Password field<br>4. Click "Sign in" button<br>5. Wait for redirect to /projects page<br>6. Click account_circle button to open user menu<br>7. Click "Log out" menu item<br>8. Wait for redirect to /login page<br>9. Verify URL is /login |
| **Test Data** | Email: testuser@example.com<br>Password: Password123! |
| **Expected Result** | User is logged out and redirected to login page |
| **Automation** | `test_logout_redirects_to_login` in `TestLogout` |

---

## 2. User Management Module

### 2.1 Account Settings Tests (test_account_settings.py)

#### TC-020: Navigate to Account Settings from Menu
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-020 |
| **Test Name** | Navigate to Account Settings from Navigation Menu |
| **Module** | User Management - Account Settings |
| **Priority** | High |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Open user menu from navigation bar<br>2. Click Account Settings menu item<br>3. Verify URL changes to /user-settings |
| **Test Data** | N/A |
| **Expected Result** | User is navigated to the Account Settings page at /user-settings |
| **Automation** | `test_account_settings_accessible_from_nav` in `TestAccountSettings` |

#### TC-021: Profile Information Display
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-021 |
| **Test Name** | Account Settings Profile Information Display |
| **Module** | User Management - Account Settings |
| **Priority** | High |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to account settings page<br>2. Verify profile heading is visible<br>3. Verify name input field is visible<br>4. Verify email input field is visible |
| **Test Data** | N/A |
| **Expected Result** | Profile information (name and email fields) is displayed correctly on the Account Settings page |
| **Automation** | `test_account_settings_shows_profile` in `TestAccountSettings` |

#### TC-022: Save Changes Button Disabled State
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-022 |
| **Test Name** | Save Changes Button Disabled Without Edits |
| **Module** | User Management - Account Settings |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to account settings page<br>2. Verify Save Changes button is disabled |
| **Test Data** | N/A |
| **Expected Result** | The Save Changes button is in a disabled state |
| **Automation** | `test_save_changes_disabled_without_edits` in `TestAccountSettings` |

#### TC-023: Save Changes Button Enabled After Edit
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-023 |
| **Test Name** | Save Changes Button Enabled After Name Edit |
| **Module** | User Management - Account Settings |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to account settings page<br>2. Update name field to "Updated User"<br>3. Verify Save Changes button is enabled |
| **Test Data** | Name: Updated User |
| **Expected Result** | The Save Changes button becomes enabled after the name field is modified |
| **Automation** | `test_save_changes_enabled_after_editing_name` in `TestAccountSettings` |

#### TC-024: Change Password Section Visibility
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-024 |
| **Test Name** | Change Password Section Display |
| **Module** | User Management - Account Settings |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to account settings page<br>2. Verify Change Password heading is visible<br>3. Verify Current Password input field is visible<br>4. Verify New Password input field is visible<br>5. Verify Change Password button is disabled |
| **Test Data** | N/A |
| **Expected Result** | Change Password section is visible with all required fields and button is disabled |
| **Automation** | `test_change_password_section_visible` in `TestAccountSettings` |

#### TC-025: Delete Account Button Visibility
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-025 |
| **Test Name** | Delete Account Button Visibility |
| **Module** | User Management - Account Settings |
| **Priority** | Low |
| **Severity** | Minor |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to account settings page<br>2. Verify Delete Account button is visible |
| **Test Data** | N/A |
| **Expected Result** | The Delete Account button is visible on the Account Settings page |
| **Automation** | `test_delete_account_button_visible` in `TestAccountSettings` |

#### TC-026: User Menu Logout Option
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-026 |
| **Test Name** | User Menu Logout and Account Settings Options |
| **Module** | User Management - Account Settings |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Open user menu from navigation bar<br>2. Verify logout option is visible<br>3. Verify account settings option is visible |
| **Test Data** | N/A |
| **Expected Result** | Both logout and account settings options are visible in the user menu |
| **Automation** | `test_nav_user_menu_shows_logout_option` in `TestAccountSettings` |

---

## 3. Project Management Module

### 3.1 Projects Tests (test_projects.py)

#### TC-027: Projects Dashboard Empty State
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-027 |
| **Test Name** | Projects Dashboard Empty State Display |
| **Module** | Project Management - Projects |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to /projects page<br>2. Verify "Projects" heading is visible<br>3. Verify page displays either empty state message or projects list |
| **Test Data** | N/A |
| **Expected Result** | The projects page loads with the Projects heading visible |
| **Automation** | `test_projects_page_shows_empty_state` in `TestProjects` |

#### TC-028: New Project Button Visibility
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-028 |
| **Test Name** | New Project Button Visibility |
| **Module** | Project Management - Projects |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to /projects page<br>2. Verify "New Project" button is visible |
| **Test Data** | N/A |
| **Expected Result** | The New Project button is visible on the projects page |
| **Automation** | `test_new_project_button_visible` in `TestProjects` |

#### TC-029: Create Project Dialog Opens
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-029 |
| **Test Name** | Create Project Dialog Display |
| **Module** | Project Management - Projects |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to /projects page<br>2. Click "New Project" button<br>3. Verify "Create a new project" heading is visible<br>4. Verify "Project Name" input field is visible<br>5. Verify "Project Description" input field is visible<br>6. Verify "Create" button is disabled by default |
| **Test Data** | N/A |
| **Expected Result** | The create project dialog opens with all required fields and Create button is disabled |
| **Automation** | `test_create_project_dialog_opens` in `TestProjects` |

#### TC-030: Create Button Enabled on Name Entry
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-030 |
| **Test Name** | Create Project Button Enabled State |
| **Module** | Project Management - Projects |
| **Priority** | High |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to /projects page<br>2. Click "New Project" button to open dialog<br>3. Enter "Test Project" in Project Name field<br>4. Verify "Create" button is enabled |
| **Test Data** | Project Name: Test Project |
| **Expected Result** | The Create button becomes enabled after entering a project name |
| **Automation** | `test_create_project_button_enabled_with_name` in `TestProjects` |

#### TC-031: Create Project Successfully
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-031 |
| **Test Name** | Create New Project and Verify in List |
| **Module** | Project Management - Projects |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Generate unique project name<br>2. Navigate to /projects page<br>3. Click "New Project" button<br>4. Enter unique name in Project Name field<br>5. Enter "Created by automation" in Project Description field<br>6. Click "Create" button<br>7. Wait for redirect to /projects page<br>8. Verify project with unique name appears in the list |
| **Test Data** | Project Name: Project_{uuid}<br>Project Description: Created by automation |
| **Expected Result** | Project is created and appears in the projects list with the correct name |
| **Automation** | `test_create_project_appears_in_list` in `TestProjects` |

#### TC-032: Cancel Create Project Dialog
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-032 |
| **Test Name** | Cancel Create Project Dialog |
| **Module** | Project Management - Projects |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to /projects page<br>2. Click "New Project" button<br>3. Verify dialog is visible<br>4. Click "Cancel" button<br>5. Verify dialog is closed |
| **Test Data** | N/A |
| **Expected Result** | The create project dialog is closed and user returns to projects list |
| **Automation** | `test_create_project_cancel_closes_dialog` in `TestProjects` |

#### TC-033: Project Shows Stats
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-033 |
| **Test Name** | Project Card Displays Statistics |
| **Module** | Project Management - Projects |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Generate unique project name<br>2. Navigate to /projects page<br>3. Create new project with unique name<br>4. Wait for redirect to /projects page<br>5. Locate project card<br>6. Verify "terms" count is visible on the card<br>7. Verify "locales" count is visible on the card |
| **Test Data** | Project Name: Stats_{uuid} |
| **Expected Result** | Project card displays terms and locales statistics |
| **Automation** | `test_project_shows_stats` in `TestProjects` |

#### TC-034: Click Project Navigates to Translations
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-034 |
| **Test Name** | Navigate to Translations Page from Project |
| **Module** | Project Management - Projects |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Generate unique project name<br>2. Navigate to /projects page<br>3. Create new project with unique name<br>4. Wait for redirect to /projects page<br>5. Click on project heading<br>6. Verify URL matches /projects/{id}/translations pattern |
| **Test Data** | Project Name: Nav_{uuid} |
| **Expected Result** | User is navigated to the project's translations page |
| **Automation** | `test_click_project_navigates_to_translations` in `TestProjects` |

### 3.2 Project Settings Tests (test_project_settings.py)

#### TC-035: Settings Page Shows Project Details
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-035 |
| **Test Name** | Project Settings Page Displays Project Details |
| **Module** | Project Management - Settings |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its settings page |
| **Test Steps** | 1. Navigate to project settings page<br>2. Verify "Project Settings" heading is visible<br>3. Verify Project Name input has the correct value<br>4. Verify Project Description input has the correct value |
| **Test Data** | Project Name: Settings_{uuid}<br>Project Description: Original description |
| **Expected Result** | Settings page displays the correct project name and description |
| **Automation** | `test_settings_page_shows_project_details` in `TestProjectSettings` |

#### TC-036: Settings Shows Plan Info
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-036 |
| **Test Name** | Project Settings Displays Plan Information |
| **Module** | Project Management - Settings |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its settings page |
| **Test Steps** | 1. Navigate to project settings page<br>2. Verify "Plan name: Open source" text is displayed |
| **Test Data** | N/A |
| **Expected Result** | The plan name "Open source" is displayed on the settings page |
| **Automation** | `test_settings_shows_plan_info` in `TestProjectSettings` |

#### TC-037: Save Changes Updates Project Name
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-037 |
| **Test Name** | Save Project Name Changes |
| **Module** | Project Management - Settings |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its settings page |
| **Test Steps** | 1. Navigate to project settings page<br>2. Generate new unique project name<br>3. Update Project Name input with new name<br>4. Click "Save changes" button<br>5. Verify Project Name input shows new value |
| **Test Data** | New Project Name: Renamed_{uuid} |
| **Expected Result** | The project name is updated and saved successfully |
| **Automation** | `test_save_changes_updates_project_name` in `TestProjectSettings` |

#### TC-038: Delete Project Button Visible
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-038 |
| **Test Name** | Delete Project Button Visibility |
| **Module** | Project Management - Settings |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its settings page |
| **Test Steps** | 1. Navigate to project settings page<br>2. Verify "Delete project" button is visible |
| **Test Data** | N/A |
| **Expected Result** | The Delete project button is visible on the settings page |
| **Automation** | `test_delete_project_button_visible` in `TestProjectSettings` |

#### TC-039: Cancel Reverts Changes
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-039 |
| **Test Name** | Cancel Button Reverts Project Name Changes |
| **Module** | Project Management - Settings |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its settings page |
| **Test Steps** | 1. Navigate to project settings page<br>2. Update Project Name to "Should Not Save"<br>3. Click "Cancel" button<br>4. Verify Project Name input reverts to original value |
| **Test Data** | Temporary Name: Should Not Save |
| **Expected Result** | The project name reverts to its original value after clicking Cancel |
| **Automation** | `test_cancel_reverts_changes` in `TestProjectSettings` |

### 3.3 Project Terms Tests (test_terms.py)

#### TC-040: Terms Page Empty State
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-040 |
| **Test Name** | Terms Page Empty State Display |
| **Module** | Project Management - Terms |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A new project exists with no terms |
| **Test Steps** | 1. Navigate to project terms page<br>2. Verify "Project terms are empty" heading is visible |
| **Test Data** | N/A |
| **Expected Result** | The terms page displays the empty state message |
| **Automation** | `test_terms_page_shows_empty_state` in `TestTerms` |

#### TC-041: New Term Dialog Opens
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-041 |
| **Test Name** | New Term Dialog Display |
| **Module** | Project Management - Terms |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its terms page |
| **Test Steps** | 1. Click "New Term" button<br>2. Verify "Add a new Term" heading is visible<br>3. Verify "New term value" input field is visible<br>4. Verify "Context" input field is visible<br>5. Verify "Add" button is disabled by default |
| **Test Data** | N/A |
| **Expected Result** | The new term dialog opens with all required fields and Add button is disabled |
| **Automation** | `test_new_term_dialog_opens` in `TestTerms` |

#### TC-042: Add Button Enabled with Term Value
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-042 |
| **Test Name** | Add Term Button Enabled State |
| **Module** | Project Management - Terms |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its terms page |
| **Test Steps** | 1. Click "New Term" button<br>2. Enter "some.term" in New term value field<br>3. Verify "Add" button is enabled |
| **Test Data** | Term Value: some.term |
| **Expected Result** | The Add button becomes enabled after entering a term value |
| **Automation** | `test_add_button_enabled_with_term_value` in `TestTerms` |

#### TC-043: Create Term Successfully
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-043 |
| **Test Name** | Create New Term and Verify in List |
| **Module** | Project Management - Terms |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its terms page |
| **Test Steps** | 1. Generate unique term value<br>2. Click "New Term" button<br>3. Enter unique term value in New term value field<br>4. Click "Add" button<br>5. Verify term appears in the terms list |
| **Test Data** | Term Value: term.{uuid} |
| **Expected Result** | The term is created and appears in the terms list |
| **Automation** | `test_create_term_appears_in_list` in `TestTerms` |

#### TC-044: Create Term with Context
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-044 |
| **Test Name** | Create Term with Context Information |
| **Module** | Project Management - Terms |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its terms page |
| **Test Steps** | 1. Generate unique term value<br>2. Click "New Term" button<br>3. Enter unique term value in New term value field<br>4. Enter "Some context text" in Context field<br>5. Click "Add" button<br>6. Verify term appears in the terms list |
| **Test Data** | Term Value: menu.{uuid}<br>Context: Some context text |
| **Expected Result** | The term is created with context and appears in the terms list |
| **Automation** | `test_create_term_with_context` in `TestTerms` |

#### TC-045: Delete Term
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-045 |
| **Test Name** | Delete Existing Term |
| **Module** | Project Management - Terms |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its terms page |
| **Test Steps** | 1. Generate unique term value<br>2. Click "New Term" button<br>3. Enter unique term value in New term value field<br>4. Click "Add" button to create the term<br>5. Click close/delete button on the term row<br>6. Verify term is removed from the list |
| **Test Data** | Term Value: delete.{uuid} |
| **Expected Result** | The term is deleted and no longer visible in the terms list |
| **Automation** | `test_delete_term` in `TestTerms` |

#### TC-046: Search Filters Terms List
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-046 |
| **Test Name** | Term Search Functionality |
| **Module** | Project Management - Terms |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its terms page |
| **Test Steps** | 1. Click "New Term" button<br>2. Enter "alpha.key" in New term value field and click Add<br>3. Click "New Term" button again<br>4. Enter "beta.key" in New term value field and click Add<br>5. Enter "alpha" in Search field<br>6. Verify only alpha.key is visible in the list |
| **Test Data** | Term 1: alpha.key<br>Term 2: beta.key<br>Search Query: alpha |
| **Expected Result** | Only terms matching the search query "alpha" are displayed |
| **Automation** | `test_term_search_filters_list` in `TestTerms` |

#### TC-047: Cancel New Term Dialog
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-047 |
| **Test Name** | Cancel New Term Dialog |
| **Module** | Project Management - Terms |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its terms page |
| **Test Steps** | 1. Click "New Term" button<br>2. Click "Cancel" button<br>3. Verify dialog is closed |
| **Test Data** | N/A |
| **Expected Result** | The new term dialog is closed |
| **Automation** | `test_cancel_new_term_dialog` in `TestTerms` |

### 3.4 Project Labels Tests (test_labels.py)

#### TC-048: Labels Page Empty State
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-048 |
| **Test Name** | Labels Page Empty State Display |
| **Module** | Project Management - Labels |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A new project exists with no labels |
| **Test Steps** | 1. Navigate to project labels page<br>2. Verify "Project labels are empty" heading is visible |
| **Test Data** | N/A |
| **Expected Result** | The labels page displays the empty state message |
| **Automation** | `test_labels_page_shows_empty_state` in `TestLabels` |

#### TC-049: New Label Dialog Opens
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-049 |
| **Test Name** | New Label Dialog Display |
| **Module** | Project Management - Labels |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its labels page |
| **Test Steps** | 1. Click "New Label" button<br>2. Verify "Create a new Label" heading is visible<br>3. Verify "Label name" input field is visible<br>4. Verify "Label color" input field is visible<br>5. Verify "Preview" text is visible |
| **Test Data** | N/A |
| **Expected Result** | The new label dialog opens with all required fields and preview |
| **Automation** | `test_new_label_dialog_opens` in `TestLabels` |

#### TC-050: Label Dialog Default Name
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-050 |
| **Test Name** | Label Dialog Default Name Value |
| **Module** | Project Management - Labels |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its labels page |
| **Test Steps** | 1. Click "New Label" button<br>2. Verify default label name is "Example label" |
| **Test Data** | N/A |
| **Expected Result** | The label name field is pre-filled with "Example label" |
| **Automation** | `test_label_dialog_has_default_name` in `TestLabels` |

#### TC-051: Label Dialog Default Color
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-051 |
| **Test Name** | Label Dialog Default Color Value |
| **Module** | Project Management - Labels |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its labels page |
| **Test Steps** | 1. Click "New Label" button<br>2. Get the default color value from Label color input<br>3. Verify the color value starts with # (valid HEX format) |
| **Test Data** | N/A |
| **Expected Result** | The default color value is a valid HEX color code |
| **Automation** | `test_label_dialog_has_default_color` in `TestLabels` |

#### TC-052: Create Label Successfully
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-052 |
| **Test Name** | Create New Label and Verify in List |
| **Module** | Project Management - Labels |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its labels page |
| **Test Steps** | 1. Generate unique label name<br>2. Click "New Label" button<br>3. Enter unique label name in Label name field<br>4. Click "Create" button<br>5. Verify label appears in the labels list |
| **Test Data** | Label Name: Label_{uuid} |
| **Expected Result** | The label is created and appears in the labels list |
| **Automation** | `test_create_label_appears_in_list` in `TestLabels` |

#### TC-053: Cancel New Label Dialog
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-053 |
| **Test Name** | Cancel New Label Dialog |
| **Module** | Project Management - Labels |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its labels page |
| **Test Steps** | 1. Click "New Label" button<br>2. Click "Cancel" button<br>3. Verify dialog is closed |
| **Test Data** | N/A |
| **Expected Result** | The new label dialog is closed |
| **Automation** | `test_cancel_label_dialog` in `TestLabels` |

#### TC-054: Close New Label Dialog
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-054 |
| **Test Name** | Close New Label Dialog via Close Button |
| **Module** | Project Management - Labels |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its labels page |
| **Test Steps** | 1. Click "New Label" button<br>2. Click "Close" button<br>3. Verify dialog is closed |
| **Test Data** | N/A |
| **Expected Result** | The new label dialog is closed |
| **Automation** | `test_close_label_dialog` in `TestLabels` |

#### TC-055: Randomize Label Color
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-055 |
| **Test Name** | Randomize Label Color Button Functionality |
| **Module** | Project Management - Labels |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its labels page |
| **Test Steps** | 1. Click "New Label" button<br>2. Get the initial color value from Label color input<br>3. Click randomize color button (autorenew)<br>4. Get the new color value from Label color input<br>5. Verify the color value has changed |
| **Test Data** | N/A |
| **Expected Result** | The color value changes after clicking the randomize button |
| **Automation** | `test_randomize_color_button_changes_color` in `TestLabels` |

### 3.5 Project Team Tests (test_team.py)

#### TC-056: Team Page Shows Current User
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-056 |
| **Test Name** | Team Page Displays Current User |
| **Module** | Project Management - Team |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its team page |
| **Test Steps** | 1. Navigate to project team page<br>2. Verify "Project Team" heading is visible<br>3. Verify current user information (Test User testuser@example.com) is displayed |
| **Test Data** | N/A |
| **Expected Result** | The team page displays the current user's information |
| **Automation** | `test_team_page_shows_current_user` in `TestTeam` |

#### TC-057: Current User Admin Role
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-057 |
| **Test Name** | Current User Has Admin Role |
| **Module** | Project Management - Team |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its team page |
| **Test Steps** | 1. Navigate to project team page<br>2. Verify "Admin" role is displayed for the current user |
| **Test Data** | N/A |
| **Expected Result** | The current user is displayed with Admin role |
| **Automation** | `test_current_user_has_admin_role` in `TestTeam` |

#### TC-058: Add Team Member Button Visible
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-058 |
| **Test Name** | Add Team Member Button Visibility |
| **Module** | Project Management - Team |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its team page |
| **Test Steps** | 1. Navigate to project team page<br>2. Verify "Add team member" button is visible |
| **Test Data** | N/A |
| **Expected Result** | The Add team member button is visible on the team page |
| **Automation** | `test_add_team_member_button_visible` in `TestTeam` |

### 3.6 Project Translations Tests (test_translations.py)

#### TC-059: Translations Page Empty State
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-059 |
| **Test Name** | Translations Page Empty Locale State |
| **Module** | Project Management - Translations |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists with at least one term but no locales |
| **Test Steps** | 1. Navigate to project translations page<br>2. Verify "Project locales are empty" heading is visible |
| **Test Data** | N/A |
| **Expected Result** | The translations page displays the empty locale state message |
| **Automation** | `test_translations_page_shows_empty_state` in `TestTranslations` |

#### TC-060: New Locale Dialog Opens
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-060 |
| **Test Name** | New Locale Dialog Display |
| **Module** | Project Management - Translations |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its translations page |
| **Test Steps** | 1. Click "New locale" button<br>2. Verify "Add project locale" heading is visible<br>3. Verify locale search input is visible<br>4. Verify "Add selected" button is disabled by default |
| **Test Data** | N/A |
| **Expected Result** | The new locale dialog opens with search input and Add selected button is disabled |
| **Automation** | `test_new_locale_dialog_opens` in `TestTranslations` |

#### TC-061: Select Locale Enables Add Button
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-061 |
| **Test Name** | Select Locale Enables Add Selected Button |
| **Module** | Project Management - Translations |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its translations page |
| **Test Steps** | 1. Click "New locale" button<br>2. Select en_AU locale from the list<br>3. Verify "Add selected" button is enabled |
| **Test Data** | Locale: en_AU |
| **Expected Result** | The Add selected button becomes enabled after selecting a locale |
| **Automation** | `test_select_locale_enables_add_button` in `TestTranslations` |

#### TC-062: Add Locale Successfully
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-062 |
| **Test Name** | Add New Locale and Verify in List |
| **Module** | Project Management - Translations |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its translations page |
| **Test Steps** | 1. Click "New locale" button<br>2. Select en_AU locale from the list<br>3. Click "Add selected" button<br>4. Verify "English Australia" heading appears in the translations list |
| **Test Data** | Locale: en_AU |
| **Expected Result** | The English Australia locale is added and appears in the translations list |
| **Automation** | `test_add_locale_appears_in_list` in `TestTranslations` |

#### TC-063: Locale Progress Shows Zero
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-063 |
| **Test Name** | Locale Progress Bar Shows Zero Percent |
| **Module** | Project Management - Translations |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its translations page |
| **Test Steps** | 1. Click "New locale" button<br>2. Select en_AU locale from the list<br>3. Click "Add selected" button<br>4. Verify progress bar is visible<br>5. Verify "0%" progress is displayed |
| **Test Data** | Locale: en_AU |
| **Expected Result** | The progress bar shows 0% translation progress for the new locale |
| **Automation** | `test_locale_progress_bar_shows_zero` in `TestTranslations` |

#### TC-064: Click Locale Opens Translation Editor
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-064 |
| **Test Name** | Open Translation Editor from Locale |
| **Module** | Project Management - Translations |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists with at least one term and one locale |
| **Test Steps** | 1. Click "New locale" button<br>2. Select en_AU locale from the list<br>3. Click "Add selected" button<br>4. Click on "English Australia" locale name<br>5. Wait for navigation to /translations/en_AU page<br>6. Verify "Term: menu.button.save" is displayed<br>7. Verify "Context: Text for save button" is displayed<br>8. Verify "Not translated yet" input field is visible |
| **Test Data** | Locale: en_AU |
| **Expected Result** | The translation editor opens showing the term, its context, and an untranslated input field |
| **Automation** | `test_click_locale_opens_translation_editor` in `TestTranslations` |

#### TC-065: Enter and Save Translation Value
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-065 |
| **Test Name** | Enter and Save Translation Value |
| **Module** | Project Management - Translations |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists with at least one term and one locale |
| **Test Steps** | 1. Click "New locale" button<br>2. Select en_AU locale from the list<br>3. Click "Add selected" button<br>4. Click on "English Australia" locale name<br>5. Wait for navigation to /translations/en_AU page<br>6. Enter "Save" in the translation input field<br>7. Press Tab to trigger save<br>8. Verify translation input shows "Save" |
| **Test Data** | Locale: en_AU<br>Translation: Save |
| **Expected Result** | The translation value is saved and displayed in the input field |
| **Automation** | `test_enter_translation_value` in `TestTranslations` |

#### TC-066: Cancel New Locale Dialog
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-066 |
| **Test Name** | Cancel New Locale Dialog |
| **Module** | Project Management - Translations |
| **Priority** | Medium |
| **Severity** | Normal |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its translations page |
| **Test Steps** | 1. Click "New locale" button<br>2. Click "Cancel" button<br>3. Verify dialog is closed |
| **Test Data** | N/A |
| **Expected Result** | The new locale dialog is closed |
| **Automation** | `test_cancel_new_locale_dialog` in `TestTranslations` |

### 3.7 Project API Keys Tests (test_api_keys.py)

#### TC-067: API Keys Page Empty State
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-067 |
| **Test Name** | API Keys Page Empty State Display |
| **Module** | Project Management - API Keys |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists with no API clients |
| **Test Steps** | 1. Navigate to project API keys page<br>2. Verify "No API clients created yet" heading is visible |
| **Test Data** | N/A |
| **Expected Result** | The API keys page displays the empty state message |
| **Automation** | `test_api_keys_page_shows_empty_state` in `TestApiKeys` |

#### TC-068: Add API Client Button Visible
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-068 |
| **Test Name** | Add API Client Button Visibility |
| **Module** | Project Management - API Keys |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its API keys page |
| **Test Steps** | 1. Navigate to project API keys page<br>2. Verify "Add API client" button is visible |
| **Test Data** | N/A |
| **Expected Result** | The Add API client button is visible on the API keys page |
| **Automation** | `test_add_api_client_button_visible` in `TestApiKeys` |

#### TC-069: API Keys Page Heading
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-069 |
| **Test Name** | API Keys Page Heading Display |
| **Module** | Project Management - API Keys |
| **Priority** | Critical |
| **Severity** | Critical |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its API keys page |
| **Test Steps** | 1. Navigate to project API keys page<br>2. Verify "API Keys" heading is visible |
| **Test Data** | N/A |
| **Expected Result** | The API Keys heading is visible on the API keys page |
| **Automation** | `test_api_keys_page_heading` in `TestApiKeys` |

---

## Summary

| Module | Test Cases |
|--------|------------|
| Authentication - Login (test_login.py) | 8 |
| Authentication - Signup (test_auth.py) | 4 |
| Authentication - Login (test_auth.py) | 6 |
| Authentication - Logout (test_auth.py) | 1 |
| User Management - Account Settings | 7 |
| Project Management - Projects | 8 |
| Project Management - Settings | 5 |
| Project Management - Terms | 8 |
| Project Management - Labels | 8 |
| Project Management - Team | 3 |
| Project Management - Translations | 8 |
| Project Management - API Keys | 3 |
| **Total** | **69** |

---

*Document generated from Ever Traduora Automation test suite*
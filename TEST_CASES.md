# Ever Traduora - Test Cases (ISTQB Format)

> **Project:** Ever Traduora Automation  
> **Document Type:** Test Cases Specification  
> **Format:** ISTQB Standard  
> **Generated:** 2026-04-06

---

## Table of Contents

1. [Authentication Module](#1-authentication-module)
   - [Login](#11-login)
   - [Signup](#12-signup)
   - [Logout & Session Management](#13-logout--session-management)
   - [Forgot Password](#14-forgot-password)
2. [User Management Module](#2-user-management-module)
   - [Account Settings](#21-account-settings)
3. [Project Management Module](#3-project-management-module)
   - [Projects](#31-projects)
   - [Project Settings](#32-project-settings)
   - [Project Terms](#33-project-terms)
   - [Project Labels](#34-project-labels)
   - [Project Team](#35-project-team)
   - [Project Translations](#36-project-translations)
   - [Project API Keys](#37-project-api-keys)

---

## 1. Authentication Module

### 1.1 Login

#### TC-001: Login Page UI Elements

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-001 |
| **Test Case Name** | Login Page UI Elements Verification |
| **Description** | Verify all UI elements on the login page are visible and display correct text |
| **Module** | Authentication - Login |
| **Priority** | High |
| **Severity** | Critical |
| **Test Type** | UI / Functional |
| **Preconditions** | 1. Application is running and accessible<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to the login page URL<br>2. Verify email input field is visible<br>3. Verify password input field is visible<br>4. Verify submit button is visible<br>5. Verify email placeholder text displays "Email"<br>6. Verify password placeholder text displays "Password" |
| **Test Data** | N/A |
| **Expected Result** | All login form elements (email input, password input, submit button) are visible with correct placeholder text |
| **Postconditions** | User remains on login page |

---

#### TC-002: Login with Valid Credentials

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-002 |
| **Test Case Name** | Successful Login with Valid Credentials |
| **Description** | Verify login with valid credentials redirects to the projects page |
| **Module** | Authentication - Login |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional - Smoke |
| **Preconditions** | 1. Application is running<br>2. Valid admin credentials exist in the system |
| **Test Steps** | 1. Navigate to the login page<br>2. Enter valid admin email address<br>3. Enter valid admin password<br>4. Click the "Sign in" button<br>5. Wait for page navigation to complete |
| **Test Data** | Email: Admin email from environment<br>Password: Admin password from environment |
| **Expected Result** | User is successfully logged in and redirected to the /projects page |
| **Postconditions** | User is authenticated and on the projects page |

---

#### TC-003: Login with Invalid Credentials

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-003 |
| **Test Case Name** | Failed Login with Invalid Credentials |
| **Description** | Verify login with invalid credentials shows an error message and keeps user on login page |
| **Module** | Authentication - Login |
| **Priority** | High |
| **Severity** | Normal |
| **Test Type** | Functional - Security |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to the login page<br>2. Enter invalid email address (invalid@example.com)<br>3. Enter invalid password (wrongpassword)<br>4. Click the "Sign in" button |
| **Test Data** | Email: invalid@example.com<br>Password: wrongpassword |
| **Expected Result** | User remains on the login page and an error message is displayed |
| **Postconditions** | User is not authenticated |

---

#### TC-004: Login with Empty Form

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-004 |
| **Test Case Name** | Login Form Validation with Empty Fields |
| **Description** | Verify login form validation prevents submission with empty fields |
| **Module** | Authentication - Login |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional - Validation |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to the login page<br>2. Leave email field empty<br>3. Leave password field empty<br>4. Click the "Sign in" button without entering any data |
| **Test Data** | Email: (empty)<br>Password: (empty) |
| **Expected Result** | User remains on the login page; form validation prevents submission |
| **Postconditions** | User is not authenticated |

---

#### TC-005: Login Page UI Elements (Alternative)

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-005 |
| **Test Case Name** | Login Page Renders with Required Fields |
| **Description** | Verify login page renders with all required fields and Sign in button is disabled by default |
| **Module** | Authentication - Login |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional - UI |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to the login page<br>2. Verify "Sign in" heading is visible<br>3. Verify "Email address" input field is visible<br>4. Verify "Password" input field is visible<br>5. Verify "Sign in" button is disabled by default |
| **Test Data** | N/A |
| **Expected Result** | All login page elements are visible and the Sign in button is disabled until form is filled |
| **Postconditions** | User remains on login page |

---

#### TC-006: Login Button Enabled When Form Filled

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-006 |
| **Test Case Name** | Login Button Enabled State After Form Completion |
| **Description** | Verify the login button becomes enabled when all form fields are filled |
| **Module** | Authentication - Login |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional - Validation |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to the login page<br>2. Enter a valid email address in the Email field<br>3. Enter a password in the Password field<br>4. Verify the "Sign in" button is now enabled |
| **Test Data** | Email: user@example.com<br>Password: password |
| **Expected Result** | The "Sign in" button becomes enabled after both email and password fields are filled |
| **Postconditions** | User remains on login page |

---

#### TC-007: Invalid Credentials Error Message

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-007 |
| **Test Case Name** | Login Error Message for Invalid Credentials |
| **Description** | Verify login with invalid credentials displays the specific error message "Error, unauthorized." |
| **Module** | Authentication - Login |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional - Security |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to the login page<br>2. Enter invalid email (wrong@example.com)<br>3. Enter invalid password (wrongpassword)<br>4. Click the "Sign in" button<br>5. Verify error message is displayed |
| **Test Data** | Email: wrong@example.com<br>Password: wrongpassword |
| **Expected Result** | Error message "Error, unauthorized." is displayed to the user |
| **Postconditions** | User remains on login page, not authenticated |

---

#### TC-008: Valid Login Redirects to Projects

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-008 |
| **Test Case Name** | Successful Login Redirects to Projects Page |
| **Description** | Verify login with valid credentials redirects to projects page and displays Projects heading |
| **Module** | Authentication - Login |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. Valid user credentials exist (testuser@example.com) |
| **Test Steps** | 1. Navigate to the login page<br>2. Enter valid email (testuser@example.com)<br>3. Enter valid password (Password123!)<br>4. Click the "Sign in" button<br>5. Wait for redirect to projects page<br>6. Verify "Projects" heading is visible |
| **Test Data** | Email: testuser@example.com<br>Password: Password123! |
| **Expected Result** | User is redirected to /projects page and the "Projects" heading is visible |
| **Postconditions** | User is authenticated and on projects page |

---

### 1.2 Signup

#### TC-009: Signup Page UI Elements

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-009 |
| **Test Case Name** | Signup Page UI Elements Verification |
| **Description** | Verify signup page renders with all required fields and Get started button is disabled by default |
| **Module** | Authentication - Signup |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional - UI |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to the signup page<br>2. Verify "Create an account" heading is visible<br>3. Verify "Name" input field is visible<br>4. Verify "Email Address" input field is visible<br>5. Verify "Password" input field is visible<br>6. Verify "Get started" button is disabled by default |
| **Test Data** | N/A |
| **Expected Result** | All signup page elements are visible and the Get started button is disabled until form is filled |
| **Postconditions** | User remains on signup page |

---

#### TC-010: Signup Button Enabled When Form Filled

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-010 |
| **Test Case Name** | Signup Button Enabled State After Form Completion |
| **Description** | Verify the signup button becomes enabled when all form fields are filled |
| **Module** | Authentication - Signup |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional - Validation |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to the signup page<br>2. Enter "New User" in the Name field<br>3. Enter "newuser@example.com" in the Email Address field<br>4. Enter "Password123!" in the Password field<br>5. Verify the "Get started" button is now enabled |
| **Test Data** | Name: New User<br>Email: newuser@example.com<br>Password: Password123! |
| **Expected Result** | The "Get started" button becomes enabled after all fields are filled |
| **Postconditions** | User remains on signup page |

---

#### TC-011: Successful Signup Redirects to Projects

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-011 |
| **Test Case Name** | Successful Signup Redirects to Projects Page |
| **Description** | Verify successful signup redirects to the projects page |
| **Module** | Authentication - Signup |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Generate a unique email for signup<br>2. Navigate to the signup page<br>3. Enter "Test User" in the Name field<br>4. Enter the unique email in the Email Address field<br>5. Enter "Password123!" in the Password field<br>6. Click the "Get started" button<br>7. Wait for redirect to projects page<br>8. Verify "Projects" heading is visible |
| **Test Data** | Name: Test User<br>Email: user_{uuid}@example.com (unique)<br>Password: Password123! |
| **Expected Result** | User is redirected to /projects page and the "Projects" heading is visible |
| **Postconditions** | New user account is created and user is authenticated |

---

#### TC-012: Signup Link from Login Page

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-012 |
| **Test Case Name** | Navigate to Signup from Login Page |
| **Description** | Verify the signup link on the login page navigates to the signup page |
| **Module** | Authentication - Navigation |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Navigation |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to the login page<br>2. Click the "Sign up" link<br>3. Verify the URL changes to /signup |
| **Test Data** | N/A |
| **Expected Result** | User is navigated to the signup page |
| **Postconditions** | User is on signup page |

---

### 1.3 Logout & Session Management

#### TC-013: Logout Functionality

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-013 |
| **Test Case Name** | Logout and Session Clearance |
| **Description** | Verify logout functionality clears session and redirects to login page |
| **Module** | Authentication - Logout |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional - Security |
| **Preconditions** | 1. Application is running<br>2. User is logged in with admin credentials |
| **Test Steps** | 1. Login with valid admin credentials<br>2. Verify redirect to projects page<br>3. Click logout via navigation menu<br>4. Verify redirect to login page<br>5. Navigate directly to the projects page URL<br>6. Verify redirect back to login page |
| **Test Data** | Admin credentials from environment |
| **Expected Result** | User is logged out, redirected to login page, and protected routes are inaccessible |
| **Postconditions** | User session is cleared |

---

#### TC-014: Protected Routes Redirect

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-014 |
| **Test Case Name** | Protected Routes Redirect Unauthenticated Users |
| **Description** | Verify accessing protected routes without authentication redirects to login page |
| **Module** | Authentication - Security |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Security |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate directly to the /projects page URL<br>2. Verify redirect to login page |
| **Test Data** | N/A |
| **Expected Result** | User is redirected to the login page when attempting to access protected routes |
| **Postconditions** | User remains unauthenticated |

---

### 1.4 Forgot Password

#### TC-015: Forgot Password Link Visible

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-015 |
| **Test Case Name** | Forgot Password Link Visibility |
| **Description** | Verify the forgot password link is visible on the login page |
| **Module** | Authentication - Navigation |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Navigation |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to the login page<br>2. Verify "Forgot your password?" link is visible |
| **Test Data** | N/A |
| **Expected Result** | The "Forgot your password?" link is visible on the login page |
| **Postconditions** | User remains on login page |

---

#### TC-016: Forgot Password Link Navigation

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-016 |
| **Test Case Name** | Forgot Password Link Navigation |
| **Description** | Verify clicking the forgot password link navigates to the forgot password page |
| **Module** | Authentication - Navigation |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Navigation |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to the login page<br>2. Click the "Forgot your password?" link<br>3. Verify URL changes to /forgot-password |
| **Test Data** | N/A |
| **Expected Result** | User is navigated to the forgot password page |
| **Postconditions** | User is on forgot password page |

---

#### TC-017: Navigate to Forgot Password from Login (POM)

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-017 |
| **Test Case Name** | Navigate to Forgot Password via Page Object |
| **Description** | Verify forgot password link navigates correctly using Page Object Model |
| **Module** | Authentication - Navigation |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Navigation |
| **Preconditions** | 1. Application is running<br>2. User is not authenticated |
| **Test Steps** | 1. Navigate to login page using LoginPage object<br>2. Click forgot password link using page object method<br>3. Verify forgot password page email input is visible |
| **Test Data** | N/A |
| **Expected Result** | Forgot password page loads with email input field visible |
| **Postconditions** | User is on forgot password page |

---

## 2. User Management Module

### 2.1 Account Settings

#### TC-018: Navigate to Account Settings

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-018 |
| **Test Case Name** | Navigate to Account Settings from Navigation Menu |
| **Description** | Verify Account Settings page is accessible from the navigation menu |
| **Module** | User Management - Account Settings |
| **Priority** | High |
| **Severity** | Critical |
| **Test Type** | Functional - Navigation |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Open the user menu from navigation bar<br>2. Click "Account Settings" menu item<br>3. Verify URL changes to /user-settings |
| **Test Data** | N/A |
| **Expected Result** | User is navigated to the Account Settings page at /user-settings |
| **Postconditions** | User is on Account Settings page |

---

#### TC-019: Profile Information Display

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-019 |
| **Test Case Name** | Account Settings Profile Information Display |
| **Description** | Verify Account Settings page displays user profile information correctly |
| **Module** | User Management - Account Settings |
| **Priority** | High |
| **Severity** | Critical |
| **Test Type** | Functional - UI |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to Account Settings page<br>2. Verify profile heading is visible<br>3. Verify name input field is visible and contains user name<br>4. Verify email input field is visible and contains user email |
| **Test Data** | N/A |
| **Expected Result** | Profile information (name and email) is displayed correctly on the Account Settings page |
| **Postconditions** | User remains on Account Settings page |

---

#### TC-020: Save Changes Button Disabled State

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-020 |
| **Test Case Name** | Save Changes Button Disabled Without Edits |
| **Description** | Verify the Save Changes button is disabled when no edits have been made |
| **Module** | User Management - Account Settings |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional - Validation |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to Account Settings page<br>2. Verify the "Save Changes" button is disabled |
| **Test Data** | N/A |
| **Expected Result** | The "Save Changes" button is in a disabled state |
| **Postconditions** | User remains on Account Settings page |

---

#### TC-021: Save Changes Button Enabled After Edit

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-021 |
| **Test Case Name** | Save Changes Button Enabled After Name Edit |
| **Description** | Verify the Save Changes button becomes enabled after editing the name field |
| **Module** | User Management - Account Settings |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional - Validation |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to Account Settings page<br>2. Update the name field to "Updated User"<br>3. Verify the "Save Changes" button is now enabled |
| **Test Data** | New Name: Updated User |
| **Expected Result** | The "Save Changes" button becomes enabled after the name field is modified |
| **Postconditions** | User remains on Account Settings page with unsaved changes |

---

#### TC-022: Change Password Section Visibility

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-022 |
| **Test Case Name** | Change Password Section Display |
| **Description** | Verify the Change Password section is visible with all required fields |
| **Module** | User Management - Account Settings |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional - UI |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to Account Settings page<br>2. Verify "Change Password" heading is visible<br>3. Verify "Current Password" input field is visible<br>4. Verify "New Password" input field is visible<br>5. Verify "Change Password" button is disabled by default |
| **Test Data** | N/A |
| **Expected Result** | Change Password section is visible with all required fields and button is disabled |
| **Postconditions** | User remains on Account Settings page |

---

#### TC-023: Delete Account Button Visibility

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-023 |
| **Test Case Name** | Delete Account Button Visibility |
| **Description** | Verify the Delete Account button is visible on the Account Settings page |
| **Module** | User Management - Account Settings |
| **Priority** | Low |
| **Severity** | Minor |
| **Test Type** | Functional - UI |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to Account Settings page<br>2. Verify the "Delete Account" button is visible |
| **Test Data** | N/A |
| **Expected Result** | The "Delete Account" button is visible on the Account Settings page |
| **Postconditions** | User remains on Account Settings page |

---

#### TC-024: User Menu Logout Option

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-024 |
| **Test Case Name** | User Menu Logout and Account Settings Options |
| **Description** | Verify the user menu displays logout and account settings options |
| **Module** | User Management - Navigation |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional - Navigation |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Open the user menu from navigation bar<br>2. Verify logout option is visible<br>3. Verify account settings option is visible |
| **Test Data** | N/A |
| **Expected Result** | Both logout and account settings options are visible in the user menu |
| **Postconditions** | User menu remains open |

---

## 3. Project Management Module

### 3.1 Projects

#### TC-025: Projects Dashboard Empty State

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-025 |
| **Test Case Name** | Projects Dashboard Empty State Display |
| **Description** | Verify the projects page shows the correct state for a new user |
| **Module** | Project Management - Projects |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to the /projects page<br>2. Verify "Projects" heading is visible<br>3. Verify the page displays either empty state message or projects list |
| **Test Data** | N/A |
| **Expected Result** | The projects page loads with the "Projects" heading visible |
| **Postconditions** | User remains on projects page |

---

#### TC-026: New Project Button Visibility

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-026 |
| **Test Case Name** | New Project Button Visibility |
| **Description** | Verify the "New Project" button is visible on the projects page |
| **Module** | Project Management - Projects |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to the /projects page<br>2. Verify the "New Project" button is visible |
| **Test Data** | N/A |
| **Expected Result** | The "New Project" button is visible on the projects page |
| **Postconditions** | User remains on projects page |

---

#### TC-027: Create Project Dialog Opens

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-027 |
| **Test Case Name** | Create Project Dialog Display |
| **Description** | Verify the create project dialog opens and shows the correct fields |
| **Module** | Project Management - Projects |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to the /projects page<br>2. Click the "New Project" button<br>3. Verify "Create a new project" heading is visible<br>4. Verify "Project Name" input field is visible<br>5. Verify "Project Description" input field is visible<br>6. Verify "Create" button is disabled by default |
| **Test Data** | N/A |
| **Expected Result** | The create project dialog opens with all required fields and Create button is disabled |
| **Postconditions** | Create project dialog is open |

---

#### TC-028: Create Button Enabled on Name Entry

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-028 |
| **Test Case Name** | Create Project Button Enabled State |
| **Description** | Verify the Create button becomes enabled when a project name is entered |
| **Module** | Project Management - Projects |
| **Priority** | High |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to the /projects page<br>2. Click the "New Project" button to open dialog<br>3. Enter "Test Project" in the Project Name field<br>4. Verify the "Create" button is now enabled |
| **Test Data** | Project Name: Test Project |
| **Expected Result** | The "Create" button becomes enabled after entering a project name |
| **Postconditions** | Create project dialog remains open with form partially filled |

---

#### TC-029: Create Project Successfully

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-029 |
| **Test Case Name** | Create New Project and Verify in List |
| **Description** | Verify a project is created successfully and appears in the projects list |
| **Module** | Project Management - Projects |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Generate a unique project name<br>2. Navigate to the /projects page<br>3. Click the "New Project" button<br>4. Enter the project name in the Project Name field<br>5. Enter "Created by automation" in the Project Description field<br>6. Click the "Create" button<br>7. Wait for redirect to projects list<br>8. Verify the new project appears in the list |
| **Test Data** | Project Name: Project_{uuid}<br>Description: Created by automation |
| **Expected Result** | Project is created and appears in the projects list with the correct name |
| **Postconditions** | New project exists in the system |

---

#### TC-030: Cancel Create Project Dialog

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-030 |
| **Test Case Name** | Cancel Create Project Dialog |
| **Description** | Verify the cancel button closes the create project dialog |
| **Module** | Project Management - Projects |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Navigate to the /projects page<br>2. Click the "New Project" button<br>3. Verify the dialog is visible<br>4. Click the "Cancel" button<br>5. Verify the dialog is closed |
| **Test Data** | N/A |
| **Expected Result** | The create project dialog is closed and user returns to projects list |
| **Postconditions** | User is on projects page, no project created |

---

#### TC-031: Project Shows Stats

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-031 |
| **Test Case Name** | Project Card Displays Statistics |
| **Description** | Verify the project card displays statistics like terms and locales count |
| **Module** | Project Management - Projects |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated |
| **Test Steps** | 1. Generate a unique project name<br>2. Navigate to the /projects page<br>3. Create a new project with the unique name<br>4. Wait for redirect to projects list<br>5. Locate the project card<br>6. Verify "terms" count is visible on the card<br>7. Verify "locales" count is visible on the card |
| **Test Data** | Project Name: Stats_{uuid} |
| **Expected Result** | Project card displays terms and locales statistics |
| **Postconditions** | New project exists in the system |

---

#### TC-032: Click Project Navigates to Translations

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-032 |
| **Test Case Name** | Navigate to Translations Page from Project |
| **Description** | Verify clicking on a project navigates to its translations page |
| **Module** | Project Management - Navigation |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Navigation |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. At least one project exists |
| **Test Steps** | 1. Generate a unique project name<br>2. Navigate to the /projects page<br>3. Create a new project with the unique name<br>4. Wait for redirect to projects list<br>5. Click on the project heading<br>6. Verify URL matches the translations page pattern |
| **Test Data** | Project Name: Nav_{uuid} |
| **Expected Result** | User is navigated to the project's translations page (/projects/{id}/translations) |
| **Postconditions** | User is on the project translations page |

---

### 3.2 Project Settings

#### TC-033: Settings Page Shows Project Details

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-033 |
| **Test Case Name** | Project Settings Page Displays Project Details |
| **Description** | Verify the settings page shows the project name and description correctly |
| **Module** | Project Management - Project Settings |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its settings page |
| **Test Steps** | 1. Navigate to the project settings page via fixture<br>2. Verify "Project Settings" heading is visible<br>3. Verify Project Name input has the correct project name value<br>4. Verify Project Description input has the correct description value |
| **Test Data** | Project Name: Settings_{uuid}<br>Description: Original description |
| **Expected Result** | Settings page displays the correct project name and description |
| **Postconditions** | User remains on project settings page |

---

#### TC-034: Settings Shows Plan Info

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-034 |
| **Test Case Name** | Project Settings Displays Plan Information |
| **Description** | Verify the settings page shows the project plan information |
| **Module** | Project Management - Project Settings |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its settings page |
| **Test Steps** | 1. Navigate to the project settings page via fixture<br>2. Verify "Plan name: Open source" text is displayed |
| **Test Data** | N/A |
| **Expected Result** | The plan name "Open source" is displayed on the settings page |
| **Postconditions** | User remains on project settings page |

---

#### TC-035: Save Changes Updates Project Name

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-035 |
| **Test Case Name** | Save Project Name Changes |
| **Description** | Verify saving project name changes works correctly |
| **Module** | Project Management - Project Settings |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its settings page |
| **Test Steps** | 1. Navigate to the project settings page via fixture<br>2. Generate a new unique project name<br>3. Update the Project Name input with the new name<br>4. Click the "Save changes" button<br>5. Verify the Project Name input shows the new value |
| **Test Data** | New Project Name: Renamed_{uuid} |
| **Expected Result** | The project name is updated and saved successfully |
| **Postconditions** | Project name is updated in the system |

---

#### TC-036: Cancel Reverts Changes

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-036 |
| **Test Case Name** | Cancel Button Reverts Project Name Changes |
| **Description** | Verify the cancel button reverts unsaved project name changes |
| **Module** | Project Management - Project Settings |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its settings page |
| **Test Steps** | 1. Navigate to the project settings page via fixture<br>2. Update the Project Name to "Should Not Save"<br>3. Click the "Cancel" button<br>4. Verify the Project Name input reverts to the original value |
| **Test Data** | Temporary Name: Should Not Save |
| **Expected Result** | The project name reverts to its original value after clicking Cancel |
| **Postconditions** | Project name remains unchanged |

---

#### TC-037: Delete Project Button Visible

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-037 |
| **Test Case Name** | Delete Project Button Visibility |
| **Description** | Verify the delete project button is visible on the settings page |
| **Module** | Project Management - Project Settings |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its settings page |
| **Test Steps** | 1. Navigate to the project settings page via fixture<br>2. Verify the "Delete project" button is visible |
| **Test Data** | N/A |
| **Expected Result** | The "Delete project" button is visible on the settings page |
| **Postconditions** | User remains on project settings page |

---

### 3.3 Project Terms

#### TC-038: Terms Page Empty State

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-038 |
| **Test Case Name** | Terms Page Empty State Display |
| **Description** | Verify the terms page shows empty state for a new project |
| **Module** | Project Management - Project Terms |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A new project exists with no terms |
| **Test Steps** | 1. Navigate to the project terms page via fixture<br>2. Verify "Project terms are empty" heading is visible |
| **Test Data** | N/A |
| **Expected Result** | The terms page displays the empty state message |
| **Postconditions** | User remains on terms page |

---

#### TC-039: New Term Dialog Opens

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-039 |
| **Test Case Name** | New Term Dialog Display |
| **Description** | Verify the new term dialog opens correctly with all required fields |
| **Module** | Project Management - Project Terms |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its terms page |
| **Test Steps** | 1. Click the "New Term" button<br>2. Verify "Add a new Term" heading is visible<br>3. Verify "New term value" input field is visible<br>4. Verify "Context" input field is visible<br>5. Verify "Add" button is disabled by default |
| **Test Data** | N/A |
| **Expected Result** | The new term dialog opens with all required fields and Add button is disabled |
| **Postconditions** | New term dialog is open |

---

#### TC-040: Add Button Enabled with Term Value

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-040 |
| **Test Case Name** | Add Term Button Enabled State |
| **Description** | Verify the Add button becomes enabled when a term value is entered |
| **Module** | Project Management - Project Terms |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its terms page |
| **Test Steps** | 1. Click the "New Term" button<br>2. Enter "some.term" in the New term value field<br>3. Verify the "Add" button is now enabled |
| **Test Data** | Term Value: some.term |
| **Expected Result** | The "Add" button becomes enabled after entering a term value |
| **Postconditions** | New term dialog remains open with term value entered |

---

#### TC-041: Create Term Successfully

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-041 |
| **Test Case Name** | Create New Term and Verify in List |
| **Description** | Verify a term is created successfully and appears in the terms list |
| **Module** | Project Management - Project Terms |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its terms page |
| **Test Steps** | 1. Generate a unique term value<br>2. Click the "New Term" button<br>3. Enter the term value in the New term value field<br>4. Click the "Add" button<br>5. Verify the term appears in the terms list |
| **Test Data** | Term Value: term.{uuid} |
| **Expected Result** | The term is created and appears in the terms list |
| **Postconditions** | New term exists in the project |

---

#### TC-042: Create Term with Context

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-042 |
| **Test Case Name** | Create Term with Context Information |
| **Description** | Verify a term is created with context information |
| **Module** | Project Management - Project Terms |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its terms page |
| **Test Steps** | 1. Generate a unique term value<br>2. Click the "New Term" button<br>3. Enter the term value in the New term value field<br>4. Enter "Some context text" in the Context field<br>5. Click the "Add" button<br>6. Verify the term appears in the terms list |
| **Test Data** | Term Value: menu.{uuid}<br>Context: Some context text |
| **Expected Result** | The term is created with context and appears in the terms list |
| **Postconditions** | New term with context exists in the project |

---

#### TC-043: Delete Term

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-043 |
| **Test Case Name** | Delete Existing Term |
| **Description** | Verify a term can be deleted from the terms list |
| **Module** | Project Management - Project Terms |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its terms page |
| **Test Steps** | 1. Generate a unique term value<br>2. Click the "New Term" button<br>3. Enter the term value in the New term value field<br>4. Click the "Add" button to create the term<br>5. Click the close/delete button on the term row<br>6. Verify the term is removed from the list |
| **Test Data** | Term Value: delete.{uuid} |
| **Expected Result** | The term is deleted and no longer visible in the terms list |
| **Postconditions** | Term is removed from the project |

---

#### TC-044: Search Filters Terms List

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-044 |
| **Test Case Name** | Term Search Functionality |
| **Description** | Verify the search functionality filters the terms list correctly |
| **Module** | Project Management - Project Terms |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its terms page |
| **Test Steps** | 1. Add a term "alpha.key"<br>2. Add a second term "beta.key"<br>3. Enter "alpha" in the search field<br>4. Verify only "alpha.key" is visible in the list |
| **Test Data** | Term 1: alpha.key<br>Term 2: beta.key<br>Search Query: alpha |
| **Expected Result** | Only terms matching the search query "alpha" are displayed |
| **Postconditions** | Both terms exist, search filter is active |

---

#### TC-045: Cancel New Term Dialog

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-045 |
| **Test Case Name** | Cancel New Term Dialog |
| **Description** | Verify the cancel button closes the new term dialog |
| **Module** | Project Management - Project Terms |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its terms page |
| **Test Steps** | 1. Click the "New Term" button<br>2. Click the "Cancel" button<br>3. Verify the dialog is closed |
| **Test Data** | N/A |
| **Expected Result** | The new term dialog is closed |
| **Postconditions** | User remains on terms page, no term created |

---

### 3.4 Project Labels

#### TC-046: Labels Page Empty State

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-046 |
| **Test Case Name** | Labels Page Empty State Display |
| **Description** | Verify the labels page shows empty state for a new project |
| **Module** | Project Management - Project Labels |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A new project exists with no labels |
| **Test Steps** | 1. Navigate to the project labels page via fixture<br>2. Verify "Project labels are empty" heading is visible |
| **Test Data** | N/A |
| **Expected Result** | The labels page displays the empty state message |
| **Postconditions** | User remains on labels page |

---

#### TC-047: New Label Dialog Opens

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-047 |
| **Test Case Name** | New Label Dialog Display |
| **Description** | Verify the new label dialog opens correctly with all required fields |
| **Module** | Project Management - Project Labels |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its labels page |
| **Test Steps** | 1. Click the "New Label" button<br>2. Verify "Create a new Label" heading is visible<br>3. Verify "Label name" input field is visible<br>4. Verify "Label color" input field is visible<br>5. Verify "Preview" text is visible |
| **Test Data** | N/A |
| **Expected Result** | The new label dialog opens with all required fields and preview |
| **Postconditions** | New label dialog is open |

---

#### TC-048: Label Dialog Default Name

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-048 |
| **Test Case Name** | Label Dialog Default Name Value |
| **Description** | Verify the label dialog has a default name value |
| **Module** | Project Management - Project Labels |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its labels page |
| **Test Steps** | 1. Click the "New Label" button<br>2. Verify the default label name is "Example label" |
| **Test Data** | N/A |
| **Expected Result** | The label name field is pre-filled with "Example label" |
| **Postconditions** | New label dialog is open |

---

#### TC-049: Label Dialog Default Color

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-049 |
| **Test Case Name** | Label Dialog Default Color Value |
| **Description** | Verify the label dialog has a default color value in HEX format |
| **Module** | Project Management - Project Labels |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its labels page |
| **Test Steps** | 1. Click the "New Label" button<br>2. Get the default color value from the Label color input<br>3. Verify the color value starts with "#" (valid HEX format) |
| **Test Data** | N/A |
| **Expected Result** | The default color value is a valid HEX color code |
| **Postconditions** | New label dialog is open |

---

#### TC-050: Create Label Successfully

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-050 |
| **Test Case Name** | Create New Label and Verify in List |
| **Description** | Verify a label is created successfully and appears in the labels list |
| **Module** | Project Management - Project Labels |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its labels page |
| **Test Steps** | 1. Generate a unique label name<br>2. Click the "New Label" button<br>3. Enter the label name in the Label name field<br>4. Click the "Create" button<br>5. Verify the label appears in the labels list |
| **Test Data** | Label Name: Label_{uuid} |
| **Expected Result** | The label is created and appears in the labels list |
| **Postconditions** | New label exists in the project |

---

#### TC-051: Cancel Label Dialog

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-051 |
| **Test Case Name** | Cancel New Label Dialog |
| **Description** | Verify the cancel button closes the new label dialog |
| **Module** | Project Management - Project Labels |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its labels page |
| **Test Steps** | 1. Click the "New Label" button<br>2. Click the "Cancel" button<br>3. Verify the dialog is closed |
| **Test Data** | N/A |
| **Expected Result** | The new label dialog is closed |
| **Postconditions** | User remains on labels page, no label created |

---

#### TC-052: Close Label Dialog

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-052 |
| **Test Case Name** | Close New Label Dialog via Close Button |
| **Description** | Verify the close button closes the new label dialog |
| **Module** | Project Management - Project Labels |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its labels page |
| **Test Steps** | 1. Click the "New Label" button<br>2. Click the "Close" button<br>3. Verify the dialog is closed |
| **Test Data** | N/A |
| **Expected Result** | The new label dialog is closed |
| **Postconditions** | User remains on labels page, no label created |

---

#### TC-053: Randomize Label Color

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-053 |
| **Test Case Name** | Randomize Label Color Button Functionality |
| **Description** | Verify the randomize color button changes the label color value |
| **Module** | Project Management - Project Labels |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its labels page |
| **Test Steps** | 1. Click the "New Label" button<br>2. Get the initial color value from the Label color input<br>3. Click the randomize color button<br>4. Get the new color value from the Label color input<br>5. Verify the color value has changed |
| **Test Data** | N/A |
| **Expected Result** | The color value changes after clicking the randomize button |
| **Postconditions** | New label dialog remains open with new color value |

---

### 3.5 Project Team

#### TC-054: Team Page Shows Current User

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-054 |
| **Test Case Name** | Team Page Displays Current User |
| **Description** | Verify the team page shows the current user as a team member |
| **Module** | Project Management - Project Team |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its team page |
| **Test Steps** | 1. Navigate to the project team page via fixture<br>2. Verify "Project Team" heading is visible<br>3. Verify current user information (name and email) is displayed |
| **Test Data** | N/A |
| **Expected Result** | The team page displays the current user's information |
| **Postconditions** | User remains on team page |

---

#### TC-055: Current User Admin Role

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-055 |
| **Test Case Name** | Current User Has Admin Role |
| **Description** | Verify the current user has Admin role in the project team |
| **Module** | Project Management - Project Team |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its team page |
| **Test Steps** | 1. Navigate to the project team page via fixture<br>2. Verify "Admin" role is displayed for the current user |
| **Test Data** | N/A |
| **Expected Result** | The current user is displayed with Admin role |
| **Postconditions** | User remains on team page |

---

#### TC-056: Add Team Member Button Visible

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-056 |
| **Test Case Name** | Add Team Member Button Visibility |
| **Description** | Verify the "Add team member" button is visible on the team page |
| **Module** | Project Management - Project Team |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its team page |
| **Test Steps** | 1. Navigate to the project team page via fixture<br>2. Verify the "Add team member" button is visible |
| **Test Data** | N/A |
| **Expected Result** | The "Add team member" button is visible on the team page |
| **Postconditions** | User remains on team page |

---

### 3.6 Project Translations

#### TC-057: Translations Page Empty State

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-057 |
| **Test Case Name** | Translations Page Empty Locale State |
| **Description** | Verify the translations page shows empty state when no locales are added |
| **Module** | Project Management - Project Translations |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists with at least one term but no locales |
| **Test Steps** | 1. Navigate to the project translations page via fixture<br>2. Verify "Project locales are empty" heading is visible |
| **Test Data** | N/A |
| **Expected Result** | The translations page displays the empty locale state message |
| **Postconditions** | User remains on translations page |

---

#### TC-058: New Locale Dialog Opens

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-058 |
| **Test Case Name** | New Locale Dialog Display |
| **Description** | Verify the new locale dialog opens correctly with all required fields |
| **Module** | Project Management - Project Translations |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its translations page |
| **Test Steps** | 1. Click the "New locale" button<br>2. Verify "Add project locale" heading is visible<br>3. Verify locale search input is visible<br>4. Verify "Add selected" button is disabled by default |
| **Test Data** | N/A |
| **Expected Result** | The new locale dialog opens with search input and Add selected button is disabled |
| **Postconditions** | New locale dialog is open |

---

#### TC-059: Select Locale Enables Add Button

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-059 |
| **Test Case Name** | Select Locale Enables Add Selected Button |
| **Description** | Verify selecting a locale enables the Add selected button |
| **Module** | Project Management - Project Translations |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its translations page |
| **Test Steps** | 1. Click the "New locale" button<br>2. Select "en_AU" locale from the list<br>3. Verify the "Add selected" button is now enabled |
| **Test Data** | Locale: en_AU |
| **Expected Result** | The "Add selected" button becomes enabled after selecting a locale |
| **Postconditions** | New locale dialog remains open with locale selected |

---

#### TC-060: Add Locale Successfully

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-060 |
| **Test Case Name** | Add New Locale and Verify in List |
| **Description** | Verify adding a locale shows it in the translations list |
| **Module** | Project Management - Project Translations |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its translations page |
| **Test Steps** | 1. Click the "New locale" button<br>2. Select "en_AU" locale from the list<br>3. Click the "Add selected" button<br>4. Verify "English Australia" locale appears in the translations list |
| **Test Data** | Locale: en_AU (English Australia) |
| **Expected Result** | The English Australia locale is added and appears in the translations list |
| **Postconditions** | New locale exists in the project |

---

#### TC-061: Locale Progress Shows Zero

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-061 |
| **Test Case Name** | Locale Progress Bar Shows Zero Percent |
| **Description** | Verify the locale shows 0% progress before translations are added |
| **Module** | Project Management - Project Translations |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its translations page |
| **Test Steps** | 1. Click the "New locale" button<br>2. Select "en_AU" locale from the list<br>3. Click the "Add selected" button<br>4. Verify the progress bar is visible<br>5. Verify "0%" progress is displayed |
| **Test Data** | Locale: en_AU |
| **Expected Result** | The progress bar shows 0% translation progress for the new locale |
| **Postconditions** | New locale exists with 0% progress |

---

#### TC-062: Click Locale Opens Translation Editor

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-062 |
| **Test Case Name** | Open Translation Editor from Locale |
| **Description** | Verify clicking on a locale opens the translation editor with term details |
| **Module** | Project Management - Project Translations |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists with at least one term and one locale |
| **Test Steps** | 1. Click the "New locale" button<br>2. Select "en_AU" locale from the list<br>3. Click the "Add selected" button<br>4. Click on the "English Australia" locale name<br>5. Wait for navigation to locale-specific translation page<br>6. Verify term "menu.button.save" is displayed<br>7. Verify term context "Text for save button" is displayed<br>8. Verify translation input for untranslated term is visible |
| **Test Data** | Locale: en_AU |
| **Expected Result** | The translation editor opens showing the term, its context, and an untranslated input field |
| **Postconditions** | User is on the locale-specific translation editor page |

---

#### TC-063: Enter and Save Translation Value

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-063 |
| **Test Case Name** | Enter and Save Translation Value |
| **Description** | Verify entering a translation value saves correctly |
| **Module** | Project Management - Project Translations |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists with at least one term and one locale |
| **Test Steps** | 1. Click the "New locale" button<br>2. Select "en_AU" locale from the list<br>3. Click the "Add selected" button<br>4. Click on the "English Australia" locale name<br>5. Wait for navigation to locale-specific translation page<br>6. Enter "Save" in the translation input field<br>7. Press Tab to trigger save<br>8. Verify the translation input shows "Save" |
| **Test Data** | Locale: en_AU<br>Translation Value: Save |
| **Expected Result** | The translation value is saved and displayed in the input field |
| **Postconditions** | Translation is saved for the term in the en_AU locale |

---

#### TC-064: Cancel New Locale Dialog

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-064 |
| **Test Case Name** | Cancel New Locale Dialog |
| **Description** | Verify the cancel button closes the new locale dialog |
| **Module** | Project Management - Project Translations |
| **Priority** | Medium |
| **Severity** | Normal |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its translations page |
| **Test Steps** | 1. Click the "New locale" button<br>2. Click the "Cancel" button<br>3. Verify the dialog is closed |
| **Test Data** | N/A |
| **Expected Result** | The new locale dialog is closed |
| **Postconditions** | User remains on translations page, no locale added |

---

### 3.7 Project API Keys

#### TC-065: API Keys Page Empty State

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-065 |
| **Test Case Name** | API Keys Page Empty State Display |
| **Description** | Verify the API keys page shows empty state when no API clients exist |
| **Module** | Project Management - Project API Keys |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists with no API clients |
| **Test Steps** | 1. Navigate to the project API keys page via fixture<br>2. Verify "No API clients created yet" heading is visible |
| **Test Data** | N/A |
| **Expected Result** | The API keys page displays the empty state message |
| **Postconditions** | User remains on API keys page |

---

#### TC-066: Add API Client Button Visible

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-066 |
| **Test Case Name** | Add API Client Button Visibility |
| **Description** | Verify the "Add API client" button is visible on the API keys page |
| **Module** | Project Management - Project API Keys |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its API keys page |
| **Test Steps** | 1. Navigate to the project API keys page via fixture<br>2. Verify the "Add API client" button is visible |
| **Test Data** | N/A |
| **Expected Result** | The "Add API client" button is visible on the API keys page |
| **Postconditions** | User remains on API keys page |

---

#### TC-067: API Keys Page Heading

| Field | Details |
|-------|---------|
| **Test Case ID** | TC-067 |
| **Test Case Name** | API Keys Page Heading Display |
| **Description** | Verify the API keys page heading is visible |
| **Module** | Project Management - Project API Keys |
| **Priority** | Critical |
| **Severity** | Critical |
| **Test Type** | Functional |
| **Preconditions** | 1. Application is running<br>2. User is authenticated<br>3. A project exists and user is on its API keys page |
| **Test Steps** | 1. Navigate to the project API keys page via fixture<br>2. Verify "API Keys" heading is visible |
| **Test Data** | N/A |
| **Expected Result** | The "API Keys" heading is visible on the API keys page |
| **Postconditions** | User remains on API keys page |

---

## Test Summary

| Module | Test Cases Count |
|--------|-----------------|
| Authentication - Login | 8 |
| Authentication - Signup | 4 |
| Authentication - Logout & Session | 2 |
| Authentication - Forgot Password | 3 |
| User Management - Account Settings | 7 |
| Project Management - Projects | 8 |
| Project Management - Project Settings | 5 |
| Project Management - Project Terms | 8 |
| Project Management - Project Labels | 8 |
| Project Management - Project Team | 3 |
| Project Management - Project Translations | 8 |
| Project Management - Project API Keys | 3 |
| **Total** | **67** |

---

## Severity Distribution

| Severity | Count |
|----------|-------|
| Critical | 35 |
| Normal | 29 |
| Minor | 1 |
| Low | 2 |

---

## Priority Distribution

| Priority | Count |
|----------|-------|
| Critical | 20 |
| High | 7 |
| Medium | 33 |
| Low | 7 |

---

*Document generated from Ever Traduora Automation test suite*
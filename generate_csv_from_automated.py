import csv
import os

# Create output directory
os.makedirs("test_cases_csv", exist_ok=True)

# Test cases extracted from automated tests
test_cases = [
    # Authentication - Login (test_login.py)
    {
        "tc_id": "TC-001",
        "summary": "Login Page UI Elements Verification",
        "priority": "Critical",
        "preconditions": "1. Application is running and accessible\n2. User is not authenticated",
        "steps": [
            ("Navigate to login page", ""),
            ("Verify email input field is visible", ""),
            ("Verify password input field is visible", ""),
            ("Verify submit button is visible", ""),
            ("Verify email placeholder text displays", "Email"),
            ("Verify password placeholder text displays", "Password"),
        ],
        "expected": "All login form elements (email input, password input, submit button) are visible with correct placeholder text",
    },
    {
        "tc_id": "TC-002",
        "summary": "Successful Login with Valid Credentials",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. Valid admin credentials exist",
        "steps": [
            ("Navigate to login page", ""),
            ("Enter valid admin email address", "Admin email from environment"),
            ("Enter valid admin password", "Admin password from environment"),
            ("Click the Sign in button", ""),
            ("Verify redirect to projects page", ""),
        ],
        "expected": "User is successfully logged in and redirected to the /projects page",
    },
    {
        "tc_id": "TC-003",
        "summary": "Failed Login with Invalid Credentials",
        "priority": "High",
        "preconditions": "1. Application is running\n2. User is not authenticated",
        "steps": [
            ("Navigate to login page", ""),
            ("Enter invalid email address", "invalid@example.com"),
            ("Enter invalid password", "wrongpassword"),
            ("Click the Sign in button", ""),
        ],
        "expected": "User remains on the login page",
    },
    {
        "tc_id": "TC-004",
        "summary": "Login Form Validation with Empty Fields",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is not authenticated",
        "steps": [
            ("Navigate to login page", ""),
            ("Click the Sign in button without entering any data", ""),
        ],
        "expected": "User remains on the login page; form validation prevents submission",
    },
    {
        "tc_id": "TC-005",
        "summary": "Navigate to Signup from Login Page",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is not authenticated",
        "steps": [
            ("Navigate to login page", ""),
            ("Click the Sign up link", ""),
            ("Verify signup page loads (name input visible)", ""),
        ],
        "expected": "User is navigated to the signup page",
    },
    {
        "tc_id": "TC-006",
        "summary": "Navigate to Forgot Password from Login",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is not authenticated",
        "steps": [
            ("Navigate to login page", ""),
            ("Click the Forgot your password? link", ""),
            ("Verify forgot password page loads (email input visible)", ""),
        ],
        "expected": "User is navigated to the forgot password page",
    },
    {
        "tc_id": "TC-007",
        "summary": "Logout and Session Clearance",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. Valid admin credentials exist",
        "steps": [
            ("Login with valid admin credentials", "Admin email/password from environment"),
            ("Verify redirect to projects page", ""),
            ("Logout via navigation menu", ""),
            ("Verify redirect to login page", ""),
            ("Navigate to projects page directly", ""),
            ("Verify redirect back to login page", ""),
        ],
        "expected": "User is logged out, redirected to login page, and protected routes are inaccessible",
    },
    {
        "tc_id": "TC-008",
        "summary": "Protected Routes Redirect Unauthenticated Users",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is not authenticated",
        "steps": [
            ("Navigate directly to /projects page URL", ""),
            ("Verify redirect to login page", ""),
        ],
        "expected": "User is redirected to the login page when attempting to access protected routes",
    },
    # Authentication - Signup (test_auth.py - TestSignup)
    {
        "tc_id": "TC-009",
        "summary": "Signup Page UI Elements Verification",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is not authenticated",
        "steps": [
            ("Navigate to signup page", ""),
            ("Verify Create an account heading is visible", ""),
            ("Verify Name input field is visible", ""),
            ("Verify Email Address input field is visible", ""),
            ("Verify Password input field is visible", ""),
            ("Verify Get started button is disabled by default", ""),
        ],
        "expected": "All signup page elements are visible and the Get started button is disabled until form is filled",
    },
    {
        "tc_id": "TC-010",
        "summary": "Signup Button Enabled State After Form Completion",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is not authenticated",
        "steps": [
            ("Navigate to signup page", ""),
            ("Enter New User in Name field", "New User"),
            ("Enter newuser@example.com in Email Address field", "newuser@example.com"),
            ("Enter Password123! in Password field", "Password123!"),
            ("Verify Get started button is enabled", ""),
        ],
        "expected": "The Get started button becomes enabled after all fields are filled",
    },
    {
        "tc_id": "TC-011",
        "summary": "Successful Signup Redirects to Projects Page",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is not authenticated",
        "steps": [
            ("Generate unique email for signup", ""),
            ("Navigate to signup page", ""),
            ("Enter Test User in Name field", "Test User"),
            ("Enter unique email in Email Address field", "user_{uuid}@example.com"),
            ("Enter Password123! in Password field", "Password123!"),
            ("Click the Get started button", ""),
            ("Wait for redirect to projects page", ""),
            ("Verify Projects heading is visible", ""),
        ],
        "expected": "User is redirected to /projects page and the Projects heading is visible",
    },
    {
        "tc_id": "TC-012",
        "summary": "Navigate to Signup from Login Page",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is not authenticated",
        "steps": [
            ("Navigate to login page", ""),
            ("Click the Sign up link", ""),
            ("Verify navigated to /signup page", ""),
        ],
        "expected": "User is navigated to the signup page",
    },
    # Authentication - Login (test_auth.py - TestLogin)
    {
        "tc_id": "TC-013",
        "summary": "Login Page Renders with Required Fields",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is not authenticated",
        "steps": [
            ("Navigate to login page", ""),
            ("Verify Sign in heading is visible", ""),
            ("Verify Email address input field is visible", ""),
            ("Verify Password input field is visible", ""),
            ("Verify Sign in button is disabled by default", ""),
        ],
        "expected": "All login page elements are visible and the Sign in button is disabled until form is filled",
    },
    {
        "tc_id": "TC-014",
        "summary": "Login Button Enabled State After Form Completion",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is not authenticated",
        "steps": [
            ("Navigate to login page", ""),
            ("Enter user@example.com in Email address field", "user@example.com"),
            ("Enter password in Password field", "password"),
            ("Verify Sign in button is enabled", ""),
        ],
        "expected": "The Sign in button becomes enabled after both email and password fields are filled",
    },
    {
        "tc_id": "TC-015",
        "summary": "Login Error Message for Invalid Credentials",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is not authenticated",
        "steps": [
            ("Navigate to login page", ""),
            ("Enter wrong@example.com in Email address field", "wrong@example.com"),
            ("Enter wrongpassword in Password field", "wrongpassword"),
            ("Click the Sign in button", ""),
            ("Verify error message is displayed", ""),
        ],
        "expected": 'Error message "Error, unauthorized." is displayed to the user',
    },
    {
        "tc_id": "TC-016",
        "summary": "Successful Login Redirects to Projects Page",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. Valid user credentials exist",
        "steps": [
            ("Navigate to login page", ""),
            ("Enter testuser@example.com in Email address field", "testuser@example.com"),
            ("Enter Password123! in Password field", "Password123!"),
            ("Click the Sign in button", ""),
            ("Wait for redirect to projects page", ""),
            ("Verify Projects heading is visible", ""),
        ],
        "expected": "User is redirected to /projects page and the Projects heading is visible",
    },
    {
        "tc_id": "TC-017",
        "summary": "Forgot Password Link Visibility",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is not authenticated",
        "steps": [
            ("Navigate to login page", ""),
            ("Verify Forgot your password? link is visible", ""),
        ],
        "expected": 'The "Forgot your password?" link is visible on the login page',
    },
    {
        "tc_id": "TC-018",
        "summary": "Forgot Password Link Navigation",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is not authenticated",
        "steps": [
            ("Navigate to login page", ""),
            ("Click the Forgot your password? link", ""),
            ("Verify navigated to /forgot-password page", ""),
        ],
        "expected": "User is navigated to the forgot password page",
    },
    # Authentication - Logout (test_auth.py - TestLogout)
    {
        "tc_id": "TC-019",
        "summary": "Logout Redirects to Login Page",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. Valid user credentials exist",
        "steps": [
            ("Navigate to login page", ""),
            ("Enter testuser@example.com in Email address field", "testuser@example.com"),
            ("Enter Password123! in Password field", "Password123!"),
            ("Click the Sign in button", ""),
            ("Wait for redirect to projects page", ""),
            ("Click account_circle button to open user menu", ""),
            ("Click Log out menu item", ""),
            ("Wait for redirect to login page", ""),
            ("Verify URL is /login", ""),
        ],
        "expected": "User is logged out and redirected to login page",
    },
    # User Management - Account Settings
    {
        "tc_id": "TC-020",
        "summary": "Navigate to Account Settings from Navigation Menu",
        "priority": "High",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Open user menu from navigation bar", ""),
            ("Click Account Settings menu item", ""),
            ("Verify URL changes to /user-settings", ""),
        ],
        "expected": "User is navigated to the Account Settings page at /user-settings",
    },
    {
        "tc_id": "TC-021",
        "summary": "Account Settings Profile Information Display",
        "priority": "High",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Navigate to account settings page", ""),
            ("Verify profile heading is visible", ""),
            ("Verify name input field is visible", ""),
            ("Verify email input field is visible", ""),
        ],
        "expected": "Profile information (name and email fields) is displayed correctly on the Account Settings page",
    },
    {
        "tc_id": "TC-022",
        "summary": "Save Changes Button Disabled Without Edits",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Navigate to account settings page", ""),
            ("Verify Save Changes button is disabled", ""),
        ],
        "expected": "The Save Changes button is in a disabled state",
    },
    {
        "tc_id": "TC-023",
        "summary": "Save Changes Button Enabled After Name Edit",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Navigate to account settings page", ""),
            ("Update name field to Updated User", "Updated User"),
            ("Verify Save Changes button is enabled", ""),
        ],
        "expected": "The Save Changes button becomes enabled after the name field is modified",
    },
    {
        "tc_id": "TC-024",
        "summary": "Change Password Section Display",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Navigate to account settings page", ""),
            ("Verify Change Password heading is visible", ""),
            ("Verify Current Password input field is visible", ""),
            ("Verify New Password input field is visible", ""),
            ("Verify Change Password button is disabled", ""),
        ],
        "expected": "Change Password section is visible with all required fields and button is disabled",
    },
    {
        "tc_id": "TC-025",
        "summary": "Delete Account Button Visibility",
        "priority": "Low",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Navigate to account settings page", ""),
            ("Verify Delete Account button is visible", ""),
        ],
        "expected": "The Delete Account button is visible on the Account Settings page",
    },
    {
        "tc_id": "TC-026",
        "summary": "User Menu Logout and Account Settings Options",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Open user menu from navigation bar", ""),
            ("Verify logout option is visible", ""),
            ("Verify account settings option is visible", ""),
        ],
        "expected": "Both logout and account settings options are visible in the user menu",
    },
    # Project Management - Projects
    {
        "tc_id": "TC-027",
        "summary": "Projects Dashboard Empty State Display",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Navigate to /projects page", ""),
            ("Verify Projects heading is visible", ""),
            ("Verify page displays either empty state message or projects list", ""),
        ],
        "expected": "The projects page loads with the Projects heading visible",
    },
    {
        "tc_id": "TC-028",
        "summary": "New Project Button Visibility",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Navigate to /projects page", ""),
            ("Verify New Project button is visible", ""),
        ],
        "expected": "The New Project button is visible on the projects page",
    },
    {
        "tc_id": "TC-029",
        "summary": "Create Project Dialog Display",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Navigate to /projects page", ""),
            ("Click the New Project button", ""),
            ("Verify Create a new project heading is visible", ""),
            ("Verify Project Name input field is visible", ""),
            ("Verify Project Description input field is visible", ""),
            ("Verify Create button is disabled by default", ""),
        ],
        "expected": "The create project dialog opens with all required fields and Create button is disabled",
    },
    {
        "tc_id": "TC-030",
        "summary": "Create Project Button Enabled State",
        "priority": "High",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Navigate to /projects page", ""),
            ("Click the New Project button to open dialog", ""),
            ("Enter Test Project in Project Name field", "Test Project"),
            ("Verify Create button is enabled", ""),
        ],
        "expected": "The Create button becomes enabled after entering a project name",
    },
    {
        "tc_id": "TC-031",
        "summary": "Create New Project and Verify in List",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Generate unique project name", ""),
            ("Navigate to /projects page", ""),
            ("Click the New Project button", ""),
            ("Enter unique name in Project Name field", "Project_{uuid}"),
            ("Enter Created by automation in Project Description field", "Created by automation"),
            ("Click the Create button", ""),
            ("Wait for redirect to /projects page", ""),
            ("Verify project with unique name appears in the list", ""),
        ],
        "expected": "Project is created and appears in the projects list with the correct name",
    },
    {
        "tc_id": "TC-032",
        "summary": "Cancel Create Project Dialog",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Navigate to /projects page", ""),
            ("Click the New Project button", ""),
            ("Verify dialog is visible", ""),
            ("Click the Cancel button", ""),
            ("Verify dialog is closed", ""),
        ],
        "expected": "The create project dialog is closed and user returns to projects list",
    },
    {
        "tc_id": "TC-033",
        "summary": "Project Card Displays Statistics",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Generate unique project name", ""),
            ("Navigate to /projects page", ""),
            ("Create new project with unique name", "Stats_{uuid}"),
            ("Wait for redirect to /projects page", ""),
            ("Locate project card", ""),
            ("Verify terms count is visible on the card", ""),
            ("Verify locales count is visible on the card", ""),
        ],
        "expected": "Project card displays terms and locales statistics",
    },
    {
        "tc_id": "TC-034",
        "summary": "Navigate to Translations Page from Project",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated",
        "steps": [
            ("Generate unique project name", ""),
            ("Navigate to /projects page", ""),
            ("Create new project with unique name", "Nav_{uuid}"),
            ("Wait for redirect to /projects page", ""),
            ("Click on project heading", ""),
            ("Verify URL matches /projects/{id}/translations pattern", ""),
        ],
        "expected": "User is navigated to the project's translations page",
    },
    # Project Management - Settings
    {
        "tc_id": "TC-035",
        "summary": "Project Settings Page Displays Project Details",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its settings page",
        "steps": [
            ("Navigate to project settings page", ""),
            ("Verify Project Settings heading is visible", ""),
            ("Verify Project Name input has the correct value", "Settings_{uuid}"),
            ("Verify Project Description input has the correct value", "Original description"),
        ],
        "expected": "Settings page displays the correct project name and description",
    },
    {
        "tc_id": "TC-036",
        "summary": "Project Settings Displays Plan Information",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its settings page",
        "steps": [
            ("Navigate to project settings page", ""),
            ("Verify Plan name: Open source text is displayed", ""),
        ],
        "expected": 'The plan name "Open source" is displayed on the settings page',
    },
    {
        "tc_id": "TC-037",
        "summary": "Save Project Name Changes",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its settings page",
        "steps": [
            ("Navigate to project settings page", ""),
            ("Generate new unique project name", ""),
            ("Update Project Name input with new name", "Renamed_{uuid}"),
            ("Click the Save changes button", ""),
            ("Verify Project Name input shows new value", ""),
        ],
        "expected": "The project name is updated and saved successfully",
    },
    {
        "tc_id": "TC-038",
        "summary": "Delete Project Button Visibility",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its settings page",
        "steps": [
            ("Navigate to project settings page", ""),
            ("Verify Delete project button is visible", ""),
        ],
        "expected": "The Delete project button is visible on the settings page",
    },
    {
        "tc_id": "TC-039",
        "summary": "Cancel Button Reverts Project Name Changes",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its settings page",
        "steps": [
            ("Navigate to project settings page", ""),
            ("Update Project Name to Should Not Save", "Should Not Save"),
            ("Click the Cancel button", ""),
            ("Verify Project Name input reverts to original value", ""),
        ],
        "expected": "The project name reverts to its original value after clicking Cancel",
    },
    # Project Management - Terms
    {
        "tc_id": "TC-040",
        "summary": "Terms Page Empty State Display",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A new project exists with no terms",
        "steps": [
            ("Navigate to project terms page", ""),
            ("Verify Project terms are empty heading is visible", ""),
        ],
        "expected": "The terms page displays the empty state message",
    },
    {
        "tc_id": "TC-041",
        "summary": "New Term Dialog Display",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its terms page",
        "steps": [
            ("Click the New Term button", ""),
            ("Verify Add a new Term heading is visible", ""),
            ("Verify New term value input field is visible", ""),
            ("Verify Context input field is visible", ""),
            ("Verify Add button is disabled by default", ""),
        ],
        "expected": "The new term dialog opens with all required fields and Add button is disabled",
    },
    {
        "tc_id": "TC-042",
        "summary": "Add Term Button Enabled State",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its terms page",
        "steps": [
            ("Click the New Term button", ""),
            ("Enter some.term in New term value field", "some.term"),
            ("Verify Add button is enabled", ""),
        ],
        "expected": "The Add button becomes enabled after entering a term value",
    },
    {
        "tc_id": "TC-043",
        "summary": "Create New Term and Verify in List",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its terms page",
        "steps": [
            ("Generate unique term value", ""),
            ("Click the New Term button", ""),
            ("Enter unique term value in New term value field", "term.{uuid}"),
            ("Click the Add button", ""),
            ("Verify term appears in the terms list", ""),
        ],
        "expected": "The term is created and appears in the terms list",
    },
    {
        "tc_id": "TC-044",
        "summary": "Create Term with Context Information",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its terms page",
        "steps": [
            ("Generate unique term value", ""),
            ("Click the New Term button", ""),
            ("Enter unique term value in New term value field", "menu.{uuid}"),
            ("Enter Some context text in Context field", "Some context text"),
            ("Click the Add button", ""),
            ("Verify term appears in the terms list", ""),
        ],
        "expected": "The term is created with context and appears in the terms list",
    },
    {
        "tc_id": "TC-045",
        "summary": "Delete Existing Term",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its terms page",
        "steps": [
            ("Generate unique term value", ""),
            ("Click the New Term button", ""),
            ("Enter unique term value in New term value field", "delete.{uuid}"),
            ("Click the Add button to create the term", ""),
            ("Click close/delete button on the term row", ""),
            ("Verify term is removed from the list", ""),
        ],
        "expected": "The term is deleted and no longer visible in the terms list",
    },
    {
        "tc_id": "TC-046",
        "summary": "Term Search Functionality",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its terms page",
        "steps": [
            ("Click the New Term button", ""),
            ("Enter alpha.key in New term value field and click Add", "alpha.key"),
            ("Click the New Term button again", ""),
            ("Enter beta.key in New term value field and click Add", "beta.key"),
            ("Enter alpha in Search field", "alpha"),
            ("Verify only alpha.key is visible in the list", ""),
        ],
        "expected": 'Only terms matching the search query "alpha" are displayed',
    },
    {
        "tc_id": "TC-047",
        "summary": "Cancel New Term Dialog",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its terms page",
        "steps": [
            ("Click the New Term button", ""),
            ("Click the Cancel button", ""),
            ("Verify dialog is closed", ""),
        ],
        "expected": "The new term dialog is closed",
    },
    # Project Management - Labels
    {
        "tc_id": "TC-048",
        "summary": "Labels Page Empty State Display",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A new project exists with no labels",
        "steps": [
            ("Navigate to project labels page", ""),
            ("Verify Project labels are empty heading is visible", ""),
        ],
        "expected": "The labels page displays the empty state message",
    },
    {
        "tc_id": "TC-049",
        "summary": "New Label Dialog Display",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its labels page",
        "steps": [
            ("Click the New Label button", ""),
            ("Verify Create a new Label heading is visible", ""),
            ("Verify Label name input field is visible", ""),
            ("Verify Label color input field is visible", ""),
            ("Verify Preview text is visible", ""),
        ],
        "expected": "The new label dialog opens with all required fields and preview",
    },
    {
        "tc_id": "TC-050",
        "summary": "Label Dialog Default Name Value",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its labels page",
        "steps": [
            ("Click the New Label button", ""),
            ("Verify default label name is Example label", ""),
        ],
        "expected": 'The label name field is pre-filled with "Example label"',
    },
    {
        "tc_id": "TC-051",
        "summary": "Label Dialog Default Color Value",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its labels page",
        "steps": [
            ("Click the New Label button", ""),
            ("Get the default color value from Label color input", ""),
            ("Verify the color value starts with # (valid HEX format)", ""),
        ],
        "expected": "The default color value is a valid HEX color code",
    },
    {
        "tc_id": "TC-052",
        "summary": "Create New Label and Verify in List",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its labels page",
        "steps": [
            ("Generate unique label name", ""),
            ("Click the New Label button", ""),
            ("Enter unique label name in Label name field", "Label_{uuid}"),
            ("Click the Create button", ""),
            ("Verify label appears in the labels list", ""),
        ],
        "expected": "The label is created and appears in the labels list",
    },
    {
        "tc_id": "TC-053",
        "summary": "Cancel New Label Dialog",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its labels page",
        "steps": [
            ("Click the New Label button", ""),
            ("Click the Cancel button", ""),
            ("Verify dialog is closed", ""),
        ],
        "expected": "The new label dialog is closed",
    },
    {
        "tc_id": "TC-054",
        "summary": "Close New Label Dialog via Close Button",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its labels page",
        "steps": [
            ("Click the New Label button", ""),
            ("Click the Close button", ""),
            ("Verify dialog is closed", ""),
        ],
        "expected": "The new label dialog is closed",
    },
    {
        "tc_id": "TC-055",
        "summary": "Randomize Label Color Button Functionality",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its labels page",
        "steps": [
            ("Click the New Label button", ""),
            ("Get the initial color value from Label color input", ""),
            ("Click the randomize color button", ""),
            ("Get the new color value from Label color input", ""),
            ("Verify the color value has changed", ""),
        ],
        "expected": "The color value changes after clicking the randomize button",
    },
    # Project Management - Team
    {
        "tc_id": "TC-056",
        "summary": "Team Page Displays Current User",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its team page",
        "steps": [
            ("Navigate to project team page", ""),
            ("Verify Project Team heading is visible", ""),
            ("Verify current user information (Test User testuser@example.com) is displayed", ""),
        ],
        "expected": "The team page displays the current user's information",
    },
    {
        "tc_id": "TC-057",
        "summary": "Current User Has Admin Role",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its team page",
        "steps": [
            ("Navigate to project team page", ""),
            ("Verify Admin role is displayed for the current user", ""),
        ],
        "expected": "The current user is displayed with Admin role",
    },
    {
        "tc_id": "TC-058",
        "summary": "Add Team Member Button Visibility",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its team page",
        "steps": [
            ("Navigate to project team page", ""),
            ("Verify Add team member button is visible", ""),
        ],
        "expected": "The Add team member button is visible on the team page",
    },
    # Project Management - Translations
    {
        "tc_id": "TC-059",
        "summary": "Translations Page Empty Locale State",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists with at least one term but no locales",
        "steps": [
            ("Navigate to project translations page", ""),
            ("Verify Project locales are empty heading is visible", ""),
        ],
        "expected": "The translations page displays the empty locale state message",
    },
    {
        "tc_id": "TC-060",
        "summary": "New Locale Dialog Display",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its translations page",
        "steps": [
            ("Click the New locale button", ""),
            ("Verify Add project locale heading is visible", ""),
            ("Verify locale search input is visible", ""),
            ("Verify Add selected button is disabled by default", ""),
        ],
        "expected": "The new locale dialog opens with search input and Add selected button is disabled",
    },
    {
        "tc_id": "TC-061",
        "summary": "Select Locale Enables Add Selected Button",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its translations page",
        "steps": [
            ("Click the New locale button", ""),
            ("Select en_AU locale from the list", "en_AU"),
            ("Verify Add selected button is enabled", ""),
        ],
        "expected": "The Add selected button becomes enabled after selecting a locale",
    },
    {
        "tc_id": "TC-062",
        "summary": "Add New Locale and Verify in List",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its translations page",
        "steps": [
            ("Click the New locale button", ""),
            ("Select en_AU locale from the list", "en_AU"),
            ("Click the Add selected button", ""),
            ("Verify English Australia heading appears in the translations list", ""),
        ],
        "expected": "The English Australia locale is added and appears in the translations list",
    },
    {
        "tc_id": "TC-063",
        "summary": "Locale Progress Bar Shows Zero Percent",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its translations page",
        "steps": [
            ("Click the New locale button", ""),
            ("Select en_AU locale from the list", "en_AU"),
            ("Click the Add selected button", ""),
            ("Verify progress bar is visible", ""),
            ("Verify 0% progress is displayed", ""),
        ],
        "expected": "The progress bar shows 0% translation progress for the new locale",
    },
    {
        "tc_id": "TC-064",
        "summary": "Open Translation Editor from Locale",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists with at least one term and one locale",
        "steps": [
            ("Click the New locale button", ""),
            ("Select en_AU locale from the list", "en_AU"),
            ("Click the Add selected button", ""),
            ("Click on English Australia locale name", ""),
            ("Wait for navigation to /translations/en_AU page", ""),
            ("Verify Term: menu.button.save is displayed", ""),
            ("Verify Context: Text for save button is displayed", ""),
            ("Verify Not translated yet input field is visible", ""),
        ],
        "expected": "The translation editor opens showing the term, its context, and an untranslated input field",
    },
    {
        "tc_id": "TC-065",
        "summary": "Enter and Save Translation Value",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists with at least one term and one locale",
        "steps": [
            ("Click the New locale button", ""),
            ("Select en_AU locale from the list", "en_AU"),
            ("Click the Add selected button", ""),
            ("Click on English Australia locale name", ""),
            ("Wait for navigation to /translations/en_AU page", ""),
            ("Enter Save in the translation input field", "Save"),
            ("Press Tab to trigger save", ""),
            ("Verify translation input shows Save", ""),
        ],
        "expected": "The translation value is saved and displayed in the input field",
    },
    {
        "tc_id": "TC-066",
        "summary": "Cancel New Locale Dialog",
        "priority": "Medium",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its translations page",
        "steps": [
            ("Click the New locale button", ""),
            ("Click the Cancel button", ""),
            ("Verify dialog is closed", ""),
        ],
        "expected": "The new locale dialog is closed",
    },
    # Project Management - API Keys
    {
        "tc_id": "TC-067",
        "summary": "API Keys Page Empty State Display",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists with no API clients",
        "steps": [
            ("Navigate to project API keys page", ""),
            ("Verify No API clients created yet heading is visible", ""),
        ],
        "expected": "The API keys page displays the empty state message",
    },
    {
        "tc_id": "TC-068",
        "summary": "Add API Client Button Visibility",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its API keys page",
        "steps": [
            ("Navigate to project API keys page", ""),
            ("Verify Add API client button is visible", ""),
        ],
        "expected": "The Add API client button is visible on the API keys page",
    },
    {
        "tc_id": "TC-069",
        "summary": "API Keys Page Heading Display",
        "priority": "Critical",
        "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its API keys page",
        "steps": [
            ("Navigate to project API keys page", ""),
            ("Verify API Keys heading is visible", ""),
        ],
        "expected": "The API Keys heading is visible on the API keys page",
    },
]

# Write CSV
output_file = "test_cases_csv/Automated_Test_Cases.csv"

with open(output_file, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    # Header
    writer.writerow(["No", "Summary", "Assignee", "Priority", "Reporter", "Precondition Keys", "Data", "Action", "Expected result", "CTF_Start At"])
    
    for tc in test_cases:
        tc_id = tc["tc_id"]
        summary = tc["summary"]
        priority = tc["priority"]
        preconditions = tc["preconditions"]
        steps = tc["steps"]
        expected = tc["expected"]
        
        # First row: TC info + first step
        first_step = steps[0]
        writer.writerow([
            tc_id,
            summary,
            "",
            priority,
            "",
            preconditions,
            first_step[1],  # Data
            first_step[0],  # Action
            "",  # Expected only on last row
            ""
        ])
        
        # Middle rows: just steps
        for i, (action, data) in enumerate(steps[1:-1], 1):
            writer.writerow([
                tc_id,
                "",
                "",
                "",
                "",
                "",
                data,
                action,
                "",
                ""
            ])
        
        # Last row: step + expected result
        last_step = steps[-1]
        writer.writerow([
            tc_id,
            "",
            "",
            "",
            "",
            "",
            last_step[1],  # Data
            last_step[0],  # Action
            expected,  # Expected result
            ""
        ])

print(f"Generated: {output_file}")
print(f"Total test cases: {len(test_cases)}")

# Count total rows
total_rows = 0
for tc in test_cases:
    total_rows += len(tc["steps"])
print(f"Total rows (steps): {total_rows}")
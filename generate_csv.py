import csv
import os
import re

# Define test cases data structure parsed from TEST_CASES.md
test_cases = {
    "Authentication_Login": [
        {
            "no": "TC-001",
            "summary": "Login Page UI Elements Verification",
            "priority": "High",
            "preconditions": "1. Application is running and accessible\n2. User is not authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the login page URL", "expected": ""},
                {"data": "", "action": "Verify email input field is visible", "expected": ""},
                {"data": "", "action": "Verify password input field is visible", "expected": ""},
                {"data": "", "action": "Verify submit button is visible", "expected": ""},
                {"data": "Email", "action": "Verify email placeholder text displays", "expected": ""},
                {"data": "Password", "action": "Verify password placeholder text displays", "expected": "All login form elements (email input, password input, submit button) are visible with correct placeholder text"},
            ]
        },
        {
            "no": "TC-002",
            "summary": "Successful Login with Valid Credentials",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. Valid admin credentials exist in the system",
            "steps": [
                {"data": "", "action": "Navigate to the login page", "expected": ""},
                {"data": "Admin email from environment", "action": "Enter valid admin email address", "expected": ""},
                {"data": "Admin password from environment", "action": "Enter valid admin password", "expected": ""},
                {"data": "", "action": "Click the Sign in button", "expected": ""},
                {"data": "", "action": "Wait for page navigation to complete", "expected": "User is successfully logged in and redirected to the /projects page"},
            ]
        },
        {
            "no": "TC-003",
            "summary": "Failed Login with Invalid Credentials",
            "priority": "High",
            "preconditions": "1. Application is running\n2. User is not authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the login page", "expected": ""},
                {"data": "invalid@example.com", "action": "Enter invalid email address", "expected": ""},
                {"data": "wrongpassword", "action": "Enter invalid password", "expected": ""},
                {"data": "", "action": "Click the Sign in button", "expected": "User remains on the login page and an error message is displayed"},
            ]
        },
        {
            "no": "TC-004",
            "summary": "Login Form Validation with Empty Fields",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is not authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the login page", "expected": ""},
                {"data": "(empty)", "action": "Leave email field empty", "expected": ""},
                {"data": "(empty)", "action": "Leave password field empty", "expected": ""},
                {"data": "", "action": "Click the Sign in button without entering any data", "expected": "User remains on the login page; form validation prevents submission"},
            ]
        },
        {
            "no": "TC-005",
            "summary": "Login Page Renders with Required Fields",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is not authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the login page", "expected": ""},
                {"data": "", "action": "Verify Sign in heading is visible", "expected": ""},
                {"data": "", "action": "Verify Email address input field is visible", "expected": ""},
                {"data": "", "action": "Verify Password input field is visible", "expected": ""},
                {"data": "", "action": "Verify Sign in button is disabled by default", "expected": "All login page elements are visible and the Sign in button is disabled until form is filled"},
            ]
        },
        {
            "no": "TC-006",
            "summary": "Login Button Enabled State After Form Completion",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is not authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the login page", "expected": ""},
                {"data": "user@example.com", "action": "Enter a valid email address in the Email field", "expected": ""},
                {"data": "password", "action": "Enter a password in the Password field", "expected": ""},
                {"data": "", "action": "Verify the Sign in button is now enabled", "expected": "The Sign in button becomes enabled after both email and password fields are filled"},
            ]
        },
        {
            "no": "TC-007",
            "summary": "Login Error Message for Invalid Credentials",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is not authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the login page", "expected": ""},
                {"data": "wrong@example.com", "action": "Enter invalid email", "expected": ""},
                {"data": "wrongpassword", "action": "Enter invalid password", "expected": ""},
                {"data": "", "action": "Click the Sign in button", "expected": ""},
                {"data": "", "action": "Verify error message is displayed", "expected": "Error message 'Error, unauthorized.' is displayed to the user"},
            ]
        },
        {
            "no": "TC-008",
            "summary": "Successful Login Redirects to Projects Page",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. Valid user credentials exist (testuser@example.com)",
            "steps": [
                {"data": "", "action": "Navigate to the login page", "expected": ""},
                {"data": "testuser@example.com", "action": "Enter valid email", "expected": ""},
                {"data": "Password123!", "action": "Enter valid password", "expected": ""},
                {"data": "", "action": "Click the Sign in button", "expected": ""},
                {"data": "", "action": "Wait for redirect to projects page", "expected": ""},
                {"data": "", "action": "Verify Projects heading is visible", "expected": "User is redirected to /projects page and the Projects heading is visible"},
            ]
        },
    ],
    "Authentication_Signup": [
        {
            "no": "TC-009",
            "summary": "Signup Page UI Elements Verification",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is not authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the signup page", "expected": ""},
                {"data": "", "action": "Verify Create an account heading is visible", "expected": ""},
                {"data": "", "action": "Verify Name input field is visible", "expected": ""},
                {"data": "", "action": "Verify Email Address input field is visible", "expected": ""},
                {"data": "", "action": "Verify Password input field is visible", "expected": ""},
                {"data": "", "action": "Verify Get started button is disabled by default", "expected": "All signup page elements are visible and the Get started button is disabled until form is filled"},
            ]
        },
        {
            "no": "TC-010",
            "summary": "Signup Button Enabled State After Form Completion",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is not authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the signup page", "expected": ""},
                {"data": "New User", "action": "Enter in the Name field", "expected": ""},
                {"data": "newuser@example.com", "action": "Enter in the Email Address field", "expected": ""},
                {"data": "Password123!", "action": "Enter in the Password field", "expected": ""},
                {"data": "", "action": "Verify the Get started button is now enabled", "expected": "The Get started button becomes enabled after all fields are filled"},
            ]
        },
        {
            "no": "TC-011",
            "summary": "Successful Signup Redirects to Projects Page",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is not authenticated",
            "steps": [
                {"data": "", "action": "Generate a unique email for signup", "expected": ""},
                {"data": "", "action": "Navigate to the signup page", "expected": ""},
                {"data": "Test User", "action": "Enter in the Name field", "expected": ""},
                {"data": "user_{uuid}@example.com", "action": "Enter unique email in the Email Address field", "expected": ""},
                {"data": "Password123!", "action": "Enter in the Password field", "expected": ""},
                {"data": "", "action": "Click the Get started button", "expected": ""},
                {"data": "", "action": "Wait for redirect to projects page", "expected": ""},
                {"data": "", "action": "Verify Projects heading is visible", "expected": "User is redirected to /projects page and the Projects heading is visible"},
            ]
        },
        {
            "no": "TC-012",
            "summary": "Navigate to Signup from Login Page",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is not authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the login page", "expected": ""},
                {"data": "", "action": "Click the Sign up link", "expected": ""},
                {"data": "", "action": "Verify the URL changes to /signup", "expected": "User is navigated to the signup page"},
            ]
        },
    ],
    "Authentication_Logout_Session": [
        {
            "no": "TC-013",
            "summary": "Logout and Session Clearance",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is logged in with admin credentials",
            "steps": [
                {"data": "Admin credentials from environment", "action": "Login with valid admin credentials", "expected": ""},
                {"data": "", "action": "Verify redirect to projects page", "expected": ""},
                {"data": "", "action": "Click logout via navigation menu", "expected": ""},
                {"data": "", "action": "Verify redirect to login page", "expected": ""},
                {"data": "", "action": "Navigate directly to the projects page URL", "expected": ""},
                {"data": "", "action": "Verify redirect back to login page", "expected": "User is logged out, redirected to login page, and protected routes are inaccessible"},
            ]
        },
        {
            "no": "TC-014",
            "summary": "Protected Routes Redirect Unauthenticated Users",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is not authenticated",
            "steps": [
                {"data": "", "action": "Navigate directly to the /projects page URL", "expected": ""},
                {"data": "", "action": "Verify redirect to login page", "expected": "User is redirected to the login page when attempting to access protected routes"},
            ]
        },
    ],
    "Authentication_Forgot_Password": [
        {
            "no": "TC-015",
            "summary": "Forgot Password Link Visibility",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is not authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the login page", "expected": ""},
                {"data": "", "action": "Verify Forgot your password? link is visible", "expected": "The Forgot your password? link is visible on the login page"},
            ]
        },
        {
            "no": "TC-016",
            "summary": "Forgot Password Link Navigation",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is not authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the login page", "expected": ""},
                {"data": "", "action": "Click the Forgot your password? link", "expected": ""},
                {"data": "", "action": "Verify URL changes to /forgot-password", "expected": "User is navigated to the forgot password page"},
            ]
        },
        {
            "no": "TC-017",
            "summary": "Navigate to Forgot Password via Page Object",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is not authenticated",
            "steps": [
                {"data": "", "action": "Navigate to login page using LoginPage object", "expected": ""},
                {"data": "", "action": "Click forgot password link using page object method", "expected": ""},
                {"data": "", "action": "Verify forgot password page email input is visible", "expected": "Forgot password page loads with email input field visible"},
            ]
        },
    ],
    "User_Management_Account_Settings": [
        {
            "no": "TC-018",
            "summary": "Navigate to Account Settings from Navigation Menu",
            "priority": "High",
            "preconditions": "1. Application is running\n2. User is authenticated",
            "steps": [
                {"data": "", "action": "Open the user menu from navigation bar", "expected": ""},
                {"data": "", "action": "Click Account Settings menu item", "expected": ""},
                {"data": "", "action": "Verify URL changes to /user-settings", "expected": "User is navigated to the Account Settings page at /user-settings"},
            ]
        },
        {
            "no": "TC-019",
            "summary": "Account Settings Profile Information Display",
            "priority": "High",
            "preconditions": "1. Application is running\n2. User is authenticated",
            "steps": [
                {"data": "", "action": "Navigate to Account Settings page", "expected": ""},
                {"data": "", "action": "Verify profile heading is visible", "expected": ""},
                {"data": "", "action": "Verify name input field is visible and contains user name", "expected": ""},
                {"data": "", "action": "Verify email input field is visible and contains user email", "expected": "Profile information (name and email) is displayed correctly on the Account Settings page"},
            ]
        },
        {
            "no": "TC-020",
            "summary": "Save Changes Button Disabled Without Edits",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated",
            "steps": [
                {"data": "", "action": "Navigate to Account Settings page", "expected": ""},
                {"data": "", "action": "Verify the Save Changes button is disabled", "expected": "The Save Changes button is in a disabled state"},
            ]
        },
        {
            "no": "TC-021",
            "summary": "Save Changes Button Enabled After Name Edit",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated",
            "steps": [
                {"data": "", "action": "Navigate to Account Settings page", "expected": ""},
                {"data": "Updated User", "action": "Update the name field", "expected": ""},
                {"data": "", "action": "Verify the Save Changes button is now enabled", "expected": "The Save Changes button becomes enabled after the name field is modified"},
            ]
        },
        {
            "no": "TC-022",
            "summary": "Change Password Section Display",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated",
            "steps": [
                {"data": "", "action": "Navigate to Account Settings page", "expected": ""},
                {"data": "", "action": "Verify Change Password heading is visible", "expected": ""},
                {"data": "", "action": "Verify Current Password input field is visible", "expected": ""},
                {"data": "", "action": "Verify New Password input field is visible", "expected": ""},
                {"data": "", "action": "Verify Change Password button is disabled by default", "expected": "Change Password section is visible with all required fields and button is disabled"},
            ]
        },
        {
            "no": "TC-023",
            "summary": "Delete Account Button Visibility",
            "priority": "Low",
            "preconditions": "1. Application is running\n2. User is authenticated",
            "steps": [
                {"data": "", "action": "Navigate to Account Settings page", "expected": ""},
                {"data": "", "action": "Verify the Delete Account button is visible", "expected": "The Delete Account button is visible on the Account Settings page"},
            ]
        },
        {
            "no": "TC-024",
            "summary": "User Menu Logout and Account Settings Options",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated",
            "steps": [
                {"data": "", "action": "Open the user menu from navigation bar", "expected": ""},
                {"data": "", "action": "Verify logout option is visible", "expected": ""},
                {"data": "", "action": "Verify account settings option is visible", "expected": "Both logout and account settings options are visible in the user menu"},
            ]
        },
    ],
    "Project_Management_Projects": [
        {
            "no": "TC-025",
            "summary": "Projects Dashboard Empty State Display",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the /projects page", "expected": ""},
                {"data": "", "action": "Verify Projects heading is visible", "expected": ""},
                {"data": "", "action": "Verify the page displays either empty state message or projects list", "expected": "The projects page loads with the Projects heading visible"},
            ]
        },
        {
            "no": "TC-026",
            "summary": "New Project Button Visibility",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the /projects page", "expected": ""},
                {"data": "", "action": "Verify the New Project button is visible", "expected": "The New Project button is visible on the projects page"},
            ]
        },
        {
            "no": "TC-027",
            "summary": "Create Project Dialog Display",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the /projects page", "expected": ""},
                {"data": "", "action": "Click the New Project button", "expected": ""},
                {"data": "", "action": "Verify Create a new project heading is visible", "expected": ""},
                {"data": "", "action": "Verify Project Name input field is visible", "expected": ""},
                {"data": "", "action": "Verify Project Description input field is visible", "expected": ""},
                {"data": "", "action": "Verify Create button is disabled by default", "expected": "The create project dialog opens with all required fields and Create button is disabled"},
            ]
        },
        {
            "no": "TC-028",
            "summary": "Create Project Button Enabled State",
            "priority": "High",
            "preconditions": "1. Application is running\n2. User is authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the /projects page", "expected": ""},
                {"data": "", "action": "Click the New Project button to open dialog", "expected": ""},
                {"data": "Test Project", "action": "Enter in the Project Name field", "expected": ""},
                {"data": "", "action": "Verify the Create button is now enabled", "expected": "The Create button becomes enabled after entering a project name"},
            ]
        },
        {
            "no": "TC-029",
            "summary": "Create New Project and Verify in List",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated",
            "steps": [
                {"data": "", "action": "Generate a unique project name", "expected": ""},
                {"data": "", "action": "Navigate to the /projects page", "expected": ""},
                {"data": "", "action": "Click the New Project button", "expected": ""},
                {"data": "Project_{uuid}", "action": "Enter in the Project Name field", "expected": ""},
                {"data": "Created by automation", "action": "Enter in the Project Description field", "expected": ""},
                {"data": "", "action": "Click the Create button", "expected": ""},
                {"data": "", "action": "Wait for redirect to projects list", "expected": ""},
                {"data": "", "action": "Verify the new project appears in the list", "expected": "Project is created and appears in the projects list with the correct name"},
            ]
        },
        {
            "no": "TC-030",
            "summary": "Cancel Create Project Dialog",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated",
            "steps": [
                {"data": "", "action": "Navigate to the /projects page", "expected": ""},
                {"data": "", "action": "Click the New Project button", "expected": ""},
                {"data": "", "action": "Verify the dialog is visible", "expected": ""},
                {"data": "", "action": "Click the Cancel button", "expected": ""},
                {"data": "", "action": "Verify the dialog is closed", "expected": "The create project dialog is closed and user returns to projects list"},
            ]
        },
        {
            "no": "TC-031",
            "summary": "Project Card Displays Statistics",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated",
            "steps": [
                {"data": "", "action": "Generate a unique project name", "expected": ""},
                {"data": "", "action": "Navigate to the /projects page", "expected": ""},
                {"data": "Stats_{uuid}", "action": "Create a new project with the unique name", "expected": ""},
                {"data": "", "action": "Wait for redirect to projects list", "expected": ""},
                {"data": "", "action": "Locate the project card", "expected": ""},
                {"data": "", "action": "Verify terms count is visible on the card", "expected": ""},
                {"data": "", "action": "Verify locales count is visible on the card", "expected": "Project card displays terms and locales statistics"},
            ]
        },
        {
            "no": "TC-032",
            "summary": "Navigate to Translations Page from Project",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. At least one project exists",
            "steps": [
                {"data": "", "action": "Generate a unique project name", "expected": ""},
                {"data": "", "action": "Navigate to the /projects page", "expected": ""},
                {"data": "Nav_{uuid}", "action": "Create a new project with the unique name", "expected": ""},
                {"data": "", "action": "Wait for redirect to projects list", "expected": ""},
                {"data": "", "action": "Click on the project heading", "expected": ""},
                {"data": "", "action": "Verify URL matches the translations page pattern", "expected": "User is navigated to the project's translations page (/projects/{id}/translations)"},
            ]
        },
    ],
    "Project_Management_Settings": [
        {
            "no": "TC-033",
            "summary": "Project Settings Page Displays Project Details",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its settings page",
            "steps": [
                {"data": "", "action": "Navigate to the project settings page", "expected": ""},
                {"data": "", "action": "Verify Project Settings heading is visible", "expected": ""},
                {"data": "Settings_{uuid}", "action": "Verify Project Name input has the correct value", "expected": ""},
                {"data": "Original description", "action": "Verify Project Description input has the correct value", "expected": "Settings page displays the correct project name and description"},
            ]
        },
        {
            "no": "TC-034",
            "summary": "Project Settings Displays Plan Information",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its settings page",
            "steps": [
                {"data": "", "action": "Navigate to the project settings page", "expected": ""},
                {"data": "", "action": "Verify Plan name: Open source text is displayed", "expected": "The plan name Open source is displayed on the settings page"},
            ]
        },
        {
            "no": "TC-035",
            "summary": "Save Project Name Changes",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its settings page",
            "steps": [
                {"data": "", "action": "Navigate to the project settings page", "expected": ""},
                {"data": "", "action": "Generate a new unique project name", "expected": ""},
                {"data": "Renamed_{uuid}", "action": "Update the Project Name input with the new name", "expected": ""},
                {"data": "", "action": "Click the Save changes button", "expected": ""},
                {"data": "", "action": "Verify the Project Name input shows the new value", "expected": "The project name is updated and saved successfully"},
            ]
        },
        {
            "no": "TC-036",
            "summary": "Cancel Button Reverts Project Name Changes",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its settings page",
            "steps": [
                {"data": "", "action": "Navigate to the project settings page", "expected": ""},
                {"data": "Should Not Save", "action": "Update the Project Name to temporary value", "expected": ""},
                {"data": "", "action": "Click the Cancel button", "expected": ""},
                {"data": "", "action": "Verify the Project Name input reverts to the original value", "expected": "The project name reverts to its original value after clicking Cancel"},
            ]
        },
        {
            "no": "TC-037",
            "summary": "Delete Project Button Visibility",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its settings page",
            "steps": [
                {"data": "", "action": "Navigate to the project settings page", "expected": ""},
                {"data": "", "action": "Verify the Delete project button is visible", "expected": "The Delete project button is visible on the settings page"},
            ]
        },
    ],
    "Project_Management_Terms": [
        {
            "no": "TC-038",
            "summary": "Terms Page Empty State Display",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A new project exists with no terms",
            "steps": [
                {"data": "", "action": "Navigate to the project terms page", "expected": ""},
                {"data": "", "action": "Verify Project terms are empty heading is visible", "expected": "The terms page displays the empty state message"},
            ]
        },
        {
            "no": "TC-039",
            "summary": "New Term Dialog Display",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its terms page",
            "steps": [
                {"data": "", "action": "Click the New Term button", "expected": ""},
                {"data": "", "action": "Verify Add a new Term heading is visible", "expected": ""},
                {"data": "", "action": "Verify New term value input field is visible", "expected": ""},
                {"data": "", "action": "Verify Context input field is visible", "expected": ""},
                {"data": "", "action": "Verify Add button is disabled by default", "expected": "The new term dialog opens with all required fields and Add button is disabled"},
            ]
        },
        {
            "no": "TC-040",
            "summary": "Add Term Button Enabled State",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its terms page",
            "steps": [
                {"data": "", "action": "Click the New Term button", "expected": ""},
                {"data": "some.term", "action": "Enter in the New term value field", "expected": ""},
                {"data": "", "action": "Verify the Add button is now enabled", "expected": "The Add button becomes enabled after entering a term value"},
            ]
        },
        {
            "no": "TC-041",
            "summary": "Create New Term and Verify in List",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its terms page",
            "steps": [
                {"data": "", "action": "Generate a unique term value", "expected": ""},
                {"data": "", "action": "Click the New Term button", "expected": ""},
                {"data": "term.{uuid}", "action": "Enter in the New term value field", "expected": ""},
                {"data": "", "action": "Click the Add button", "expected": ""},
                {"data": "", "action": "Verify the term appears in the terms list", "expected": "The term is created and appears in the terms list"},
            ]
        },
        {
            "no": "TC-042",
            "summary": "Create Term with Context Information",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its terms page",
            "steps": [
                {"data": "", "action": "Generate a unique term value", "expected": ""},
                {"data": "", "action": "Click the New Term button", "expected": ""},
                {"data": "menu.{uuid}", "action": "Enter in the New term value field", "expected": ""},
                {"data": "Some context text", "action": "Enter in the Context field", "expected": ""},
                {"data": "", "action": "Click the Add button", "expected": ""},
                {"data": "", "action": "Verify the term appears in the terms list", "expected": "The term is created with context and appears in the terms list"},
            ]
        },
        {
            "no": "TC-043",
            "summary": "Delete Existing Term",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its terms page",
            "steps": [
                {"data": "", "action": "Generate a unique term value", "expected": ""},
                {"data": "", "action": "Click the New Term button", "expected": ""},
                {"data": "delete.{uuid}", "action": "Enter in the New term value field", "expected": ""},
                {"data": "", "action": "Click the Add button to create the term", "expected": ""},
                {"data": "", "action": "Click the close/delete button on the term row", "expected": ""},
                {"data": "", "action": "Verify the term is removed from the list", "expected": "The term is deleted and no longer visible in the terms list"},
            ]
        },
        {
            "no": "TC-044",
            "summary": "Term Search Functionality",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its terms page",
            "steps": [
                {"data": "", "action": "Click the New Term button", "expected": ""},
                {"data": "alpha.key", "action": "Enter in the New term value field and click Add", "expected": ""},
                {"data": "", "action": "Click the New Term button again", "expected": ""},
                {"data": "beta.key", "action": "Enter in the New term value field and click Add", "expected": ""},
                {"data": "alpha", "action": "Enter in the search field", "expected": ""},
                {"data": "", "action": "Verify only alpha.key is visible in the list", "expected": "Only terms matching the search query alpha are displayed"},
            ]
        },
        {
            "no": "TC-045",
            "summary": "Cancel New Term Dialog",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its terms page",
            "steps": [
                {"data": "", "action": "Click the New Term button", "expected": ""},
                {"data": "", "action": "Click the Cancel button", "expected": ""},
                {"data": "", "action": "Verify the dialog is closed", "expected": "The new term dialog is closed"},
            ]
        },
    ],
    "Project_Management_Labels": [
        {
            "no": "TC-046",
            "summary": "Labels Page Empty State Display",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A new project exists with no labels",
            "steps": [
                {"data": "", "action": "Navigate to the project labels page", "expected": ""},
                {"data": "", "action": "Verify Project labels are empty heading is visible", "expected": "The labels page displays the empty state message"},
            ]
        },
        {
            "no": "TC-047",
            "summary": "New Label Dialog Display",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its labels page",
            "steps": [
                {"data": "", "action": "Click the New Label button", "expected": ""},
                {"data": "", "action": "Verify Create a new Label heading is visible", "expected": ""},
                {"data": "", "action": "Verify Label name input field is visible", "expected": ""},
                {"data": "", "action": "Verify Label color input field is visible", "expected": ""},
                {"data": "", "action": "Verify Preview text is visible", "expected": "The new label dialog opens with all required fields and preview"},
            ]
        },
        {
            "no": "TC-048",
            "summary": "Label Dialog Default Name Value",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its labels page",
            "steps": [
                {"data": "", "action": "Click the New Label button", "expected": ""},
                {"data": "", "action": "Verify the default label name is Example label", "expected": "The label name field is pre-filled with Example label"},
            ]
        },
        {
            "no": "TC-049",
            "summary": "Label Dialog Default Color Value",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its labels page",
            "steps": [
                {"data": "", "action": "Click the New Label button", "expected": ""},
                {"data": "", "action": "Get the default color value from the Label color input", "expected": ""},
                {"data": "", "action": "Verify the color value starts with # (valid HEX format)", "expected": "The default color value is a valid HEX color code"},
            ]
        },
        {
            "no": "TC-050",
            "summary": "Create New Label and Verify in List",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its labels page",
            "steps": [
                {"data": "", "action": "Generate a unique label name", "expected": ""},
                {"data": "", "action": "Click the New Label button", "expected": ""},
                {"data": "Label_{uuid}", "action": "Enter in the Label name field", "expected": ""},
                {"data": "", "action": "Click the Create button", "expected": ""},
                {"data": "", "action": "Verify the label appears in the labels list", "expected": "The label is created and appears in the labels list"},
            ]
        },
        {
            "no": "TC-051",
            "summary": "Cancel New Label Dialog",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its labels page",
            "steps": [
                {"data": "", "action": "Click the New Label button", "expected": ""},
                {"data": "", "action": "Click the Cancel button", "expected": ""},
                {"data": "", "action": "Verify the dialog is closed", "expected": "The new label dialog is closed"},
            ]
        },
        {
            "no": "TC-052",
            "summary": "Close New Label Dialog via Close Button",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its labels page",
            "steps": [
                {"data": "", "action": "Click the New Label button", "expected": ""},
                {"data": "", "action": "Click the Close button", "expected": ""},
                {"data": "", "action": "Verify the dialog is closed", "expected": "The new label dialog is closed"},
            ]
        },
        {
            "no": "TC-053",
            "summary": "Randomize Label Color Button Functionality",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its labels page",
            "steps": [
                {"data": "", "action": "Click the New Label button", "expected": ""},
                {"data": "", "action": "Get the initial color value from the Label color input", "expected": ""},
                {"data": "", "action": "Click the randomize color button", "expected": ""},
                {"data": "", "action": "Get the new color value from the Label color input", "expected": ""},
                {"data": "", "action": "Verify the color value has changed", "expected": "The color value changes after clicking the randomize button"},
            ]
        },
    ],
    "Project_Management_Team": [
        {
            "no": "TC-054",
            "summary": "Team Page Displays Current User",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its team page",
            "steps": [
                {"data": "", "action": "Navigate to the project team page", "expected": ""},
                {"data": "", "action": "Verify Project Team heading is visible", "expected": ""},
                {"data": "", "action": "Verify current user information (name and email) is displayed", "expected": "The team page displays the current user's information"},
            ]
        },
        {
            "no": "TC-055",
            "summary": "Current User Has Admin Role",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its team page",
            "steps": [
                {"data": "", "action": "Navigate to the project team page", "expected": ""},
                {"data": "", "action": "Verify Admin role is displayed for the current user", "expected": "The current user is displayed with Admin role"},
            ]
        },
        {
            "no": "TC-056",
            "summary": "Add Team Member Button Visibility",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its team page",
            "steps": [
                {"data": "", "action": "Navigate to the project team page", "expected": ""},
                {"data": "", "action": "Verify the Add team member button is visible", "expected": "The Add team member button is visible on the team page"},
            ]
        },
    ],
    "Project_Management_Translations": [
        {
            "no": "TC-057",
            "summary": "Translations Page Empty Locale State",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists with at least one term but no locales",
            "steps": [
                {"data": "", "action": "Navigate to the project translations page", "expected": ""},
                {"data": "", "action": "Verify Project locales are empty heading is visible", "expected": "The translations page displays the empty locale state message"},
            ]
        },
        {
            "no": "TC-058",
            "summary": "New Locale Dialog Display",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its translations page",
            "steps": [
                {"data": "", "action": "Click the New locale button", "expected": ""},
                {"data": "", "action": "Verify Add project locale heading is visible", "expected": ""},
                {"data": "", "action": "Verify locale search input is visible", "expected": ""},
                {"data": "", "action": "Verify Add selected button is disabled by default", "expected": "The new locale dialog opens with search input and Add selected button is disabled"},
            ]
        },
        {
            "no": "TC-059",
            "summary": "Select Locale Enables Add Selected Button",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its translations page",
            "steps": [
                {"data": "", "action": "Click the New locale button", "expected": ""},
                {"data": "en_AU", "action": "Select locale from the list", "expected": ""},
                {"data": "", "action": "Verify the Add selected button is now enabled", "expected": "The Add selected button becomes enabled after selecting a locale"},
            ]
        },
        {
            "no": "TC-060",
            "summary": "Add New Locale and Verify in List",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its translations page",
            "steps": [
                {"data": "", "action": "Click the New locale button", "expected": ""},
                {"data": "en_AU", "action": "Select locale from the list", "expected": ""},
                {"data": "", "action": "Click the Add selected button", "expected": ""},
                {"data": "", "action": "Verify English Australia locale appears in the translations list", "expected": "The English Australia locale is added and appears in the translations list"},
            ]
        },
        {
            "no": "TC-061",
            "summary": "Locale Progress Bar Shows Zero Percent",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its translations page",
            "steps": [
                {"data": "", "action": "Click the New locale button", "expected": ""},
                {"data": "en_AU", "action": "Select locale from the list", "expected": ""},
                {"data": "", "action": "Click the Add selected button", "expected": ""},
                {"data": "", "action": "Verify the progress bar is visible", "expected": ""},
                {"data": "", "action": "Verify 0% progress is displayed", "expected": "The progress bar shows 0% translation progress for the new locale"},
            ]
        },
        {
            "no": "TC-062",
            "summary": "Open Translation Editor from Locale",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists with at least one term and one locale",
            "steps": [
                {"data": "", "action": "Click the New locale button", "expected": ""},
                {"data": "en_AU", "action": "Select locale from the list", "expected": ""},
                {"data": "", "action": "Click the Add selected button", "expected": ""},
                {"data": "", "action": "Click on the English Australia locale name", "expected": ""},
                {"data": "", "action": "Wait for navigation to locale-specific translation page", "expected": ""},
                {"data": "", "action": "Verify term menu.button.save is displayed", "expected": ""},
                {"data": "", "action": "Verify term context Text for save button is displayed", "expected": ""},
                {"data": "", "action": "Verify translation input for untranslated term is visible", "expected": "The translation editor opens showing the term, its context, and an untranslated input field"},
            ]
        },
        {
            "no": "TC-063",
            "summary": "Enter and Save Translation Value",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists with at least one term and one locale",
            "steps": [
                {"data": "", "action": "Click the New locale button", "expected": ""},
                {"data": "en_AU", "action": "Select locale from the list", "expected": ""},
                {"data": "", "action": "Click the Add selected button", "expected": ""},
                {"data": "", "action": "Click on the English Australia locale name", "expected": ""},
                {"data": "", "action": "Wait for navigation to locale-specific translation page", "expected": ""},
                {"data": "Save", "action": "Enter in the translation input field", "expected": ""},
                {"data": "", "action": "Press Tab to trigger save", "expected": ""},
                {"data": "", "action": "Verify the translation input shows Save", "expected": "The translation value is saved and displayed in the input field"},
            ]
        },
        {
            "no": "TC-064",
            "summary": "Cancel New Locale Dialog",
            "priority": "Medium",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its translations page",
            "steps": [
                {"data": "", "action": "Click the New locale button", "expected": ""},
                {"data": "", "action": "Click the Cancel button", "expected": ""},
                {"data": "", "action": "Verify the dialog is closed", "expected": "The new locale dialog is closed"},
            ]
        },
    ],
    "Project_Management_API_Keys": [
        {
            "no": "TC-065",
            "summary": "API Keys Page Empty State Display",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists with no API clients",
            "steps": [
                {"data": "", "action": "Navigate to the project API keys page", "expected": ""},
                {"data": "", "action": "Verify No API clients created yet heading is visible", "expected": "The API keys page displays the empty state message"},
            ]
        },
        {
            "no": "TC-066",
            "summary": "Add API Client Button Visibility",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its API keys page",
            "steps": [
                {"data": "", "action": "Navigate to the project API keys page", "expected": ""},
                {"data": "", "action": "Verify the Add API client button is visible", "expected": "The Add API client button is visible on the API keys page"},
            ]
        },
        {
            "no": "TC-067",
            "summary": "API Keys Page Heading Display",
            "priority": "Critical",
            "preconditions": "1. Application is running\n2. User is authenticated\n3. A project exists and user is on its API keys page",
            "steps": [
                {"data": "", "action": "Navigate to the project API keys page", "expected": ""},
                {"data": "", "action": "Verify API Keys heading is visible", "expected": "The API Keys heading is visible on the API keys page"},
            ]
        },
    ],
}

def write_csv(filename, test_cases_list):
    """Write test cases to CSV file"""
    filepath = os.path.join("test_cases_csv", filename)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        # Write header
        writer.writerow(['No', 'Summary', 'Assignee', 'Priority', 'Reporter', 'Precondition Keys', 'Data', 'Action', 'Expected result', 'CTF_Start At'])
        
        for tc in test_cases_list:
            tc_no = tc['no']
            summary = tc['summary']
            priority = tc['priority']
            preconditions = tc.get('preconditions', '')
            steps = tc['steps']
            
            # Write each step as a separate row
            for i, step in enumerate(steps):
                is_last_step = (i == len(steps) - 1)
                row = [
                    tc_no,  # No
                    summary if i == 0 else '',  # Summary (only on first row)
                    '',  # Assignee
                    priority if i == 0 else '',  # Priority (only on first row)
                    '',  # Reporter
                    preconditions if i == 0 else '',  # Precondition Keys (only on first row)
                    step['data'],  # Data
                    step['action'],  # Action
                    step['expected'] if is_last_step else '',  # Expected result (only on last row)
                    '',  # CTF_Start At
                ]
                writer.writerow(row)

# Create output directory
os.makedirs("test_cases_csv", exist_ok=True)

# Generate CSV files for each module
for module_name, tc_list in test_cases.items():
    csv_filename = f"{module_name}.csv"
    write_csv(csv_filename, tc_list)
    print(f"Generated: {csv_filename} ({len(tc_list)} test cases)")

print("\nAll CSV files generated successfully!")
print(f"Total modules: {len(test_cases)}")
total_tc = sum(len(tc_list) for tc_list in test_cases.values())
print(f"Total test cases: {total_tc}")
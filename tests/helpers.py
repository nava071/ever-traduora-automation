"""
Ever Traduora - Test Helpers
Updated to work with Page Object Model.
Utility functions that are not specific to any page.
"""
import logging
import os
import requests
from typing import Optional
from playwright.sync_api import Page

MAILPIT_API_URL = os.getenv("MAILPIT_API_URL", "http://localhost:8025/api/v1")


def capture_screenshot(page: Page, name: str, description: str = "") -> str:
    """Capture a full page screenshot"""
    screenshots_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "screenshots")
    os.makedirs(screenshots_dir, exist_ok=True)
    screenshot_path = os.path.join(screenshots_dir, f"{name}.png")
    page.screenshot(path=screenshot_path, full_page=True)
    logging.getLogger(__name__).debug(f"Screenshot saved: {screenshot_path}")
    return screenshot_path


def get_emails_from_mailpit(search_term: str = "") -> list:
    """
    Retrieve emails from Mailpit using its REST API.
    
    Args:
        search_term: Optional search term to filter emails.
        
    Returns:
        A list of email messages from Mailpit.
    """
    url = f"{MAILPIT_API_URL}/messages"
    params = {}
    
    if search_term:
        url = f"{MAILPIT_API_URL}/search"
        params["q"] = search_term
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get("messages", [])
    except requests.exceptions.RequestException as e:
        logging.getLogger(__name__).error(f"Failed to connect to Mailpit API: {e}")
        return []


def get_email_content(message_id: str) -> Optional[dict]:
    """
    Retrieve the full content of a specific email from Mailpit.
    
    Args:
        message_id: The ID of the message to retrieve.
        
    Returns:
        A dictionary containing the email content, or None if not found.
    """
    url = f"{MAILPIT_API_URL}/messages/{message_id}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.getLogger(__name__).error(f"Failed to retrieve message {message_id}: {e}")
        return None


def check_email_in_mailpit(page: Page, search_term: str = "") -> list:
    """
    Check Mailpit for emails using the API instead of the UI.
    
    Args:
        page: Playwright Page object (kept for backward compatibility).
        search_term: Optional search term to filter emails.
        
    Returns:
        A list of email messages matching the search term.
    """
    return get_emails_from_mailpit(search_term)


def check_email_in_mailpit_ui(page: Page, search_term: str = "") -> Page:
    """Check Mailpit for emails"""
    page.goto("http://localhost:8025", wait_until="networkidle")
    if search_term:
        search_box = page.query_selector('input[type="text"]')
        if search_box:
            search_box.fill(search_term)
    return page
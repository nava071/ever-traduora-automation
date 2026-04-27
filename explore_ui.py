#!/usr/bin/env python
"""Quick UI exploration script"""
import logging
from playwright.sync_api import sync_playwright

BASE_URL = "http://localhost:8081"
EMAIL = "local.admin@ever.co"
PASSWORD = "sTr0ngP@ssw0rd!2025"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    
    # Login
    page.goto(f"{BASE_URL}/login", wait_until="networkidle")
    page.fill('input[type="email"]', EMAIL)
    page.fill('input[type="password"]', PASSWORD)
    page.click('button:has-text("Sign in")')
    page.wait_for_load_state("networkidle")
    
    logging.info(f"Current URL: {page.url}")
    logging.info(f"Page title: {page.title()}")
    
    # Find user menu button
    logging.info("\n=== Looking for user menu button ===")
    buttons = page.query_selector_all('button')
    for btn in buttons:
        text = btn.inner_text().strip()[:80]
        aria = btn.get_attribute('aria-label') or ''
        cls = btn.get_attribute('class') or ''
        if 'account' in text.lower() or 'user' in text.lower() or 'circle' in text.lower() or 'account_circle' in cls:
            logging.debug(f"  Button text: '{text}'")
            logging.debug(f"  aria-label: '{aria}'")
            logging.debug(f"  class: '{cls}'")
            logging.debug("")
    
    # Also check for elements with account_circle
    account_elements = page.query_selector_all('[class*="account_circle"], [class*="user-menu"]')
    for el in account_elements:
        tag = el.evaluate('el => el.tagName')
        text = el.inner_text().strip()[:80]
        cls = el.get_attribute('class') or ''
        logging.debug(f"  Element: {tag}, text: '{text}', class: '{cls}'")
    
    # Try clicking user menu
    logging.info("\n=== Trying to open user menu ===")
    try:
        # Try different selectors
        for selector in [
            'button:has-text("account_circle")',
            'button:has-text("Local Admin")',
            'button:has-text("local.admin")',
            'button.mat-button:has-text("Local")',
            'button:has-text("Local Admin")',
            'button:has-text("local.admin")',
        ]:
            try:
                el = page.query_selector(selector)
                if el:
                    logging.info(f"Found with selector: {selector}")
                    el.click()
                    page.wait_for_timeout(1000)
                    
                    # Check for menu items
                    menu_items = page.query_selector_all('button, [role="menuitem"]')
                    for item in menu_items:
                        item_text = item.inner_text().strip()[:80]
                        if item_text:
                            logging.debug(f"  Menu item: '{item_text}'")
                    break
            except Exception as e:
                logging.debug(f"Selector '{selector}' failed: {e}")
    except Exception as e:
        logging.error(f"Error: {e}")
    
    # Take screenshot
    page.screenshot(path="screenshots/debug_user_menu.png", full_page=True)
    logging.info("\nScreenshot saved: screenshots/debug_user_menu.png")
    
    browser.close()
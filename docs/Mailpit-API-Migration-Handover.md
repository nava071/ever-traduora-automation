# Mailpit API Migration Handover - Ever Traduora Test Automation

## 1. Overview

This document describes the migration from using the Mailpit UI (via Playwright browser automation) to using the Mailpit REST API for email verification in the Ever Traduora test automation framework. The change eliminates the need to launch a browser for checking emails, resulting in faster and more reliable email verification.

## 2. Migration Summary

| File | Changes | Impact |
|------|---------|--------|
| `tests/helpers.py` | Replaced UI-based `check_email_in_mailpit()` with API-based implementation | Faster email retrieval, no browser overhead |
| `tests/helpers.py` | Added `get_emails_from_mailpit()` helper function | Direct API access to emails |
| `tests/helpers.py` | Added `get_email_content()` helper function | Retrieve full email content by message ID |

## 3. Mailpit API Reference

Mailpit exposes a REST API at `http://localhost:8025/api/v1/`. Key endpoints used:

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/messages` | GET | List all messages (latest first) |
| `/api/v1/search?q={query}` | GET | Search messages by keyword |
| `/api/v1/messages/{id}` | GET | Retrieve a specific message by ID |

### Response Structure

**Messages List Response:**
```json
{
  "total": 5,
  "start": 0,
  "limit": 50,
  "messages": [
    {
      "ID": "abc123",
      "From": {"Address": "sender@example.com", "Name": "Sender"},
      "To": [{"Address": "recipient@example.com", "Name": "Recipient"}],
      "Subject": "Reset Your Password",
      "Date": "2026-04-04T00:00:00Z",
      "Size": 12345
    }
  ]
}
```

**Single Message Response:**
```json
{
  "ID": "abc123",
  "From": {"Address": "sender@example.com", "Name": "Sender"},
  "To": [{"Address": "recipient@example.com", "Name": "Recipient"}],
  "Subject": "Reset Your Password",
  "Date": "2026-04-04T00:00:00Z",
  "HTML": "<html>...</html>",
  "Text": "Plain text version...",
  "Headers": {}
}
```

## 4. Files Modified

### 4.1 tests/helpers.py

**Changes:**
- Added `import requests` and `from typing import Optional`
- Added `MAILPIT_API_URL` constant (configurable via environment variable)
- Added `get_emails_from_mailpit(search_term)` function
- Added `get_email_content(message_id)` function
- Modified `check_email_in_mailpit(page, search_term)` to use API instead of UI

**Before:**
```python
def check_email_in_mailpit(page: Page, search_term: str = "") -> Page:
    """Check Mailpit for emails"""
    page.goto("http://localhost:8025", wait_until="networkidle")
    if search_term:
        search_box = page.query_selector('input[type="text"]')
        if search_box:
            search_box.fill(search_term)
    return page
```

**After:**
```python
MAILPIT_API_URL = os.getenv("MAILPIT_API_URL", "http://localhost:8025/api/v1")

def get_emails_from_mailpit(search_term: str = "") -> list:
    """Retrieve emails from Mailpit using its REST API."""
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
    """Retrieve the full content of a specific email from Mailpit."""
    url = f"{MAILPIT_API_URL}/messages/{message_id}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.getLogger(__name__).error(f"Failed to retrieve message {message_id}: {e}")
        return None

def check_email_in_mailpit(page: Page, search_term: str = "") -> list:
    """Check Mailpit for emails using the API instead of the UI."""
    return get_emails_from_mailpit(search_term)
```

## 5. Configuration

### Environment Variable

| Variable | Default | Description |
|----------|---------|-------------|
| `MAILPIT_API_URL` | `http://localhost:8025/api/v1` | Base URL for Mailpit API |

Set in `.env` file:
```bash
MAILPIT_API_URL=http://localhost:8025/api/v1
```

## 6. Usage Examples

### Basic Email Check
```python
from tests.helpers import check_email_in_mailpit

# Get all emails
emails = check_email_in_mailpit(page)

# Get emails matching search term
emails = check_email_in_mailpit(page, search_term="reset password")
```

### Retrieve Full Email Content
```python
from tests.helpers import check_email_in_mailpit, get_email_content

emails = check_email_in_mailpit(page, search_term="welcome")
if emails:
    full_email = get_email_content(emails[0]["ID"])
    html_body = full_email.get("HTML", "")
    text_body = full_email.get("Text", "")
    subject = full_email.get("Subject", "")
```

### Verify Email in Test
```python
def test_password_reset_email_sent(check_email_in_mailpit):
    # Trigger password reset
    forgot_password_page.request_reset("user@example.com")
    
    # Wait for email and verify
    emails = check_email_in_mailpit(page, search_term="user@example.com")
    assert len(emails) > 0, "Password reset email not received"
    
    # Get full content and verify reset link
    email = get_email_content(emails[0]["ID"])
    assert "reset" in email["HTML"].lower()
```

## 7. Benefits of This Migration

| Aspect | Before (UI) | After (API) |
|--------|-------------|-------------|
| **Speed** | Slow (browser navigation + rendering) | Fast (direct HTTP request) |
| **Reliability** | Dependent on UI stability | Stable REST API contract |
| **Resource Usage** | Requires browser instance | Lightweight HTTP call |
| **Search Capability** | Limited to UI search box | Full API search endpoint |
| **Email Content Access** | Requires DOM parsing | Direct JSON access to HTML/Text |
| **Error Handling** | Browser timeouts, element not found | Standard HTTP error codes |
| **CI/CD Friendly** | Needs browser setup | Works headlessly out of the box |

## 8. Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `requests` | >=2.31.0 | HTTP client for API calls |

Note: `requests` is already listed in `requirements.txt`.

## 9. Backward Compatibility

The `check_email_in_mailpit()` function signature retains the `page` parameter for backward compatibility with existing test code. However, the return type has changed from `Page` to `list`. Any tests that previously relied on the returned `Page` object will need to be updated.

### Migration Guide for Existing Tests

**Before:**
```python
email_page = check_email_in_mailpit(page, "reset")
# Interact with email_page as a Playwright Page object
```

**After:**
```python
emails = check_email_in_mailpit(page, "reset")
# emails is now a list of message objects
if emails:
    full_email = get_email_content(emails[0]["ID"])
```

## 10. Testing the Changes

To verify the API integration is working:

```bash
# Ensure Mailpit is running
docker ps | grep mailpit

# Test the API directly
curl http://localhost:8025/api/v1/messages

# Run a test that uses email verification
pytest tests/test_auth.py -v
```

## 11. Future Recommendations

1. **Add email waiting/retry logic**: Implement a polling mechanism with timeout to wait for emails to arrive
2. **Add email assertion helpers**: Create utility functions for common email assertions (e.g., `assert_email_contains_link()`, `assert_email_sent_to()`)
3. **Support email attachments**: Extend `get_email_content()` to handle and download attachments
4. **Add Mailpit health check**: Verify Mailpit is running before tests start
5. **Consider email cleanup**: Add helper to delete all emails before each test for isolation

## 12. Verification

All UI-based email checking has been removed. The `check_email_in_mailpit` function now uses the API exclusively.

---

*Last Updated: April 4, 2026*
*Author: AI Migration Task*
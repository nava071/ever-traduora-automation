"""
Ever Traduora - Test-level Conftest
Extends root conftest with test-specific fixtures.
"""
import os
import pytest
from playwright.sync_api import Page
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Test credentials - use admin credentials for authenticated tests
TEST_EMAIL = os.getenv("TEST_EMAIL", "")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "")
TEST_NAME = os.getenv("TEST_NAME", "")


@pytest.fixture
def test_credentials() -> dict:
    """Return test user credentials"""
    return {
        "email": TEST_EMAIL,
        "password": TEST_PASSWORD,
        "name": TEST_NAME,
    }

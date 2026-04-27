# Test Automation Strategy (pytest)

> A general-purpose test automation strategy using pytest and its ecosystem, applicable across backend APIs, full-stack web apps, and microservices projects.

---

## Table of Contents

1. [Goals & Principles](#1-goals--principles)
2. [Test Pyramid](#2-test-pyramid)
3. [Test Types & Scope](#3-test-types--scope)
4. [pytest Ecosystem — Full Stack](#4-pytest-ecosystem--full-stack)
5. [Folder Structure](#5-folder-structure)
6. [pytest Configuration](#6-pytest-configuration)
7. [Fixtures — The pytest Way](#7-fixtures--the-pytest-way)
8. [Naming Conventions](#8-naming-conventions)
9. [Writing Guidelines](#9-writing-guidelines)
10. [Markers & Test Selection](#10-markers--test-selection)
11. [Mocking with pytest-mock](#11-mocking-with-pytest-mock)
12. [Page Object Model (POM)](#12-page-object-model-pom)
13. [Guardrails — What NOT To Do](#13-guardrails--what-not-to-do)
14. [Test Data Management](#14-test-data-management)
15. [Environment Strategy](#15-environment-strategy)
16. [CI/CD Integration](#16-cicd-integration)
17. [Coverage Thresholds](#17-coverage-thresholds)
18. [Reporting & Observability](#18-reporting--observability)
19. [Maintenance & Governance](#19-maintenance--governance)

---

## 1. Goals & Principles

### Goals
- Catch regressions before they reach production.
- Give developers fast, confident feedback loops.
- Document expected behavior through tests (tests as living specs).
- Reduce manual QA effort on repeated scenarios.

### Core Principles

| Principle | Meaning |
|---|---|
| **Fast Feedback** | Unit and integration tests must run in seconds, not minutes. |
| **Deterministic** | Same inputs always produce the same test outcome. No flaky tests. |
| **Isolated** | Tests do not depend on each other. Order of execution must not matter. |
| **Readable** | A test should read like a specification. Any developer should understand it without explanation. |
| **Maintainable** | Tests live alongside the code they cover. Refactoring the code should not require rewriting entire test suites. |
| **Trustworthy** | A passing suite means the system works. A failing test always points to a real problem. |

---

## 2. Test Pyramid

```
          ___________
         /     E2E    \          <- Few, slow, expensive
        /_______________\
       /   Integration   \       <- Moderate count, medium speed
      /___________________\
     /        Unit          \    <- Many, fast, cheap
    /_______________________\
```

Follow the pyramid strictly:
- **Unit tests** form the base — the majority of tests.
- **Integration tests** cover how components talk to each other (DB, external services, auth).
- **E2E tests** cover critical user journeys only — not every feature.

Inverting the pyramid (too many E2E, too few unit tests) leads to slow, brittle suites.

---

## 3. Test Types & Scope

### 3.1 Unit Tests

**What to test:**
- Pure functions and business logic.
- Utility helpers, validators, formatters, transformers.
- Service/class methods with dependencies mocked via `pytest-mock`.
- Edge cases and error branches.

**What NOT to test at this level:**
- Database queries.
- HTTP layer (routes/endpoints).
- External APIs.

**Speed target:** < 5ms per test.

---

### 3.2 Integration Tests

**What to test:**
- Service + database interactions (real DB, not mocks).
- Auth flows (token generation, validation, refresh).
- Repository/DAO layer.
- Message queue producers and consumers.
- Third-party service adapters (with a sandbox or `responses` library).

**Rules:**
- Use a dedicated test database seeded fresh per suite or per test.
- Never share mutable state between integration tests.
- Use pytest fixtures with appropriate scope (`function`, `module`, `session`) to manage setup/teardown.

**Speed target:** < 500ms per test.

---

### 3.3 API / Contract Tests

**What to test:**
- HTTP endpoints — request/response shape, status codes, headers.
- Input validation (missing fields, wrong types, boundary values).
- Authentication and authorization (who can access what).
- Pagination, filtering, sorting behavior.
- Error responses (4xx, 5xx) match documented contracts.

**Tools:** `httpx` + pytest, `requests` + pytest, `pytest-httpx` for mocking HTTP calls.

**Rules:**
- Each endpoint gets at least: a happy-path test, an auth-failure test, and an invalid-input test.
- Test status codes explicitly, not just response bodies.

---

### 3.4 End-to-End (E2E) Tests

**What to test:**
- Critical user journeys only (login, sign-up, core CRUD flows, etc.).
- Cross-browser behavior if UI is involved.
- Full stack — real server, real DB, real browser/HTTP client.

**What NOT to test at this level:**
- Edge cases (handle those in unit/integration tests).
- Every permutation of form input.

**Tools:** `pytest-playwright` for browser-based E2E tests.

**Speed target:** < 30 seconds per scenario.

---

### 3.5 Performance Tests

**What to test:**
- Response time under normal load.
- Throughput at peak load.
- Degradation under stress.
- Identify bottlenecks (N+1 queries, slow endpoints).

**Tools:** `locust` (Python-native, integrates well with pytest), k6, Artillery.

**When to run:** On-demand and as a nightly job — not on every PR.

**Thresholds to define per project:**
- p95 response time for critical endpoints.
- Error rate under load (target: < 0.1%).
- Requests per second at which the system degrades.

---

### 3.6 Security Tests

**What to test:**
- OWASP Top 10 (injection, broken auth, IDOR, XSS, etc.).
- JWT/token handling (expiry, signature validation, algorithm confusion).
- Role-based access control (RBAC) enforcement.
- Sensitive data in logs or responses.

**Tools:** OWASP ZAP, `pip audit`, Bandit (Python SAST), Trivy.

**When to run:** Security scanning on every PR; full DAST scans weekly or pre-release.

---

## 4. pytest Ecosystem — Full Stack

Every test type maps to a specific set of pytest-native libraries:

| Layer | Library | Purpose |
|---|---|---|
| Unit & Integration | `pytest` | Core test runner |
| Async tests | `pytest-asyncio` | Run `async def` test functions |
| Mocking | `pytest-mock` | `mocker` fixture wrapping `unittest.mock` |
| HTTP mocking | `pytest-httpx`, `responses`, `respx` | Mock outbound HTTP calls |
| HTTP client (API tests) | `httpx`, `requests` | Make real HTTP calls in tests |
| DB isolation | `pytest-postgresql`, `testcontainers-python` | Spin up real DB per suite |
| DB transactions | SQLAlchemy session fixtures | Rollback after each test |
| Factories | `factory_boy` | Generate model instances with sensible defaults |
| Faker data | `Faker` | Generate realistic synthetic values |
| Coverage | `pytest-cov` | Measure and enforce coverage thresholds |
| Parallelism | `pytest-xdist` | Run tests across multiple workers |
| Retries | `pytest-rerunfailures` | Retry genuinely flaky external calls (not your own code) |
| E2E (browser) | `pytest-playwright` | Browser automation via Playwright |
| Parametrize | built-in `@pytest.mark.parametrize` | Data-driven tests without duplication |
| Snapshots | `syrupy` | Snapshot testing for complex response shapes |
| Test ordering | `pytest-randomly` | Randomize order to catch order-dependent bugs |
| Environment vars | `pytest-dotenv` | Load `.env.test` automatically |
| BDD (optional) | `pytest-bdd` | Gherkin-style specs for acceptance tests |

### Core `requirements-test.txt`

```
pytest
pytest-asyncio
pytest-mock
pytest-httpx
pytest-cov
pytest-xdist
pytest-randomly
pytest-dotenv
pytest-playwright
factory_boy
Faker
httpx
testcontainers[postgresql]
syrupy
```

---

## 5. Folder Structure

```
project-root/
├── src/                              # Application source code
│   └── ...
├── tests/                            # All test code lives here
│   ├── conftest.py                   # Root conftest — global fixtures (db, client, auth tokens)
│   ├── unit/                         # Unit tests — no DB, no HTTP, all mocked
│   │   ├── conftest.py               # Unit-specific fixtures
│   │   ├── services/
│   │   │   └── test_user_service.py
│   │   ├── utils/
│   │   │   └── test_formatters.py
│   │   └── models/
│   │       └── test_user_model.py
│   ├── integration/                  # Integration tests — real DB, real service layer
│   │   ├── conftest.py               # DB session fixtures, transaction rollback setup
│   │   ├── auth/
│   │   │   └── test_login_flow.py
│   │   └── repositories/
│   │       └── test_user_repository.py
│   ├── api/                          # API contract tests — real test server, real HTTP
│   │   ├── conftest.py               # ASGI test client (httpx.AsyncClient) fixture
│   │   ├── users/
│   │   │   ├── test_get_users.py
│   │   │   └── test_create_user.py
│   │   └── auth/
│   │       └── test_auth_endpoints.py
│   ├── e2e/                          # End-to-end tests — full stack, browser or HTTP
│   │   ├── conftest.py               # Playwright browser fixtures, live server URL
│   │   └── flows/
│   │       ├── test_login_journey.py
│   │       └── test_create_project_journey.py
│   ├── performance/                  # Load and stress tests (Locust scripts)
│   │   └── locustfile.py
│   ├── factories/                    # factory_boy factories for all models
│   │   ├── __init__.py
│   │   ├── user_factory.py
│   │   └── project_factory.py
│   └── helpers/                      # Shared test utilities
│       ├── __init__.py
│       ├── auth_helpers.py           # Token generation, login shortcuts
│       └── db_helpers.py             # DB seeding, cleanup utilities
├── pytest.ini                        # OR pyproject.toml [tool.pytest.ini_options]
└── .env.test                         # Test environment variables
```

### `conftest.py` Hierarchy

pytest loads `conftest.py` files bottom-up. Use this to scope fixtures correctly:

```
tests/conftest.py          ← session-scoped DB engine, global settings
tests/unit/conftest.py     ← mocked dependencies shared across unit tests
tests/integration/conftest.py  ← DB session with rollback, seeded base data
tests/api/conftest.py      ← async HTTP test client fixture
tests/e2e/conftest.py      ← Playwright browser, live server base URL
```

Never put fixtures in `conftest.py` that are only used by one test file — keep them in that file.

---

## 6. pytest Configuration

Use `pyproject.toml` as the single config file:

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
asyncio_mode = "auto"               # pytest-asyncio: all async tests run automatically
addopts = [
    "--strict-markers",             # Fail if an unknown marker is used
    "--tb=short",                   # Shorter traceback format
    "-ra",                          # Show summary of all non-passed tests
    "--randomly-seed=last",         # Repeat last random order on re-run for debugging
]
markers = [
    "unit: fast unit tests, no external dependencies",
    "integration: tests that require a real database",
    "api: HTTP contract tests against a live test server",
    "e2e: full end-to-end tests, may require a browser",
    "slow: tests expected to take > 5 seconds",
    "smoke: minimal set of tests to verify a deployment is alive",
]
env_files = [".env.test"]           # pytest-dotenv: load test env vars automatically

[tool.coverage.run]
source = ["src"]
omit = ["*/migrations/*", "*/tests/*"]

[tool.coverage.report]
fail_under = 80
show_missing = true
```

### Running Subsets

```bash
# Run only unit tests
pytest -m unit

# Run unit + integration (skip e2e)
pytest -m "unit or integration"

# Run everything except slow tests
pytest -m "not slow"

# Run a specific file
pytest tests/api/users/test_get_users.py

# Run with coverage
pytest --cov=src --cov-report=html

# Run in parallel (4 workers)
pytest -n 4

# Run and stop on first failure
pytest -x
```

---

## 7. Fixtures — The pytest Way

Fixtures are the core of pytest's power. Use them instead of `setUp`/`tearDown`.

### Fixture Scopes

| Scope | Lifetime | Use For |
|---|---|---|
| `function` (default) | One test | Most fixtures — DB sessions, clients, mocks |
| `class` | One test class | Shared setup across methods in a class |
| `module` | One test file | Expensive setup shared across a file (e.g., schema creation) |
| `session` | Entire test run | DB engine, Playwright browser instance, server process |

### Example: DB Session with Transaction Rollback

```python
# tests/integration/conftest.py
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.database import Base

@pytest.fixture(scope="session")
def engine():
    engine = create_engine(os.environ["DATABASE_URL"])
    Base.metadata.create_all(engine)
    yield engine
    Base.metadata.drop_all(engine)

@pytest.fixture
def db_session(engine):
    """Each test gets a fresh transaction that is rolled back after."""
    connection = engine.connect()
    transaction = connection.begin()
    Session = sessionmaker(bind=connection)
    session = Session()

    yield session

    session.close()
    transaction.rollback()
    connection.close()
```

### Example: Async HTTP Client (FastAPI / ASGI)

```python
# tests/api/conftest.py
import pytest
import httpx
from src.main import app

@pytest.fixture
async def client():
    async with httpx.AsyncClient(app=app, base_url="http://test") as client:
        yield client

@pytest.fixture
async def auth_client(client, user_factory):
    user = user_factory.create()
    token = generate_test_token(user.id)
    client.headers["Authorization"] = f"Bearer {token}"
    yield client
```

### Example: Authenticated User Fixture

```python
# tests/conftest.py
import pytest
from tests.factories import UserFactory

@pytest.fixture
def user(db_session):
    return UserFactory.create()

@pytest.fixture
def admin_user(db_session):
    return UserFactory.create(role="admin")
```

### Fixture Composition

Compose fixtures instead of duplicating setup:

```python
@pytest.fixture
def project(db_session, user):
    return ProjectFactory.create(owner=user)

@pytest.fixture
def project_with_translations(db_session, project):
    TranslationFactory.create_batch(5, project=project)
    return project
```

---

## 8. Naming Conventions

### File Names

```
test_<subject>.py

Examples:
  test_user_service.py          — unit tests for UserService
  test_login_flow.py            — integration test for login
  test_get_users.py             — API test for GET /users endpoint
  test_create_project_journey.py — E2E test for create-project flow
```

All test files must start with `test_`. pytest will not collect files that don't match.

### Function Names

```python
def test_<what_it_does>():
def test_<subject>_<condition>_<expected_outcome>():

# Examples:
def test_create_user_returns_201_with_valid_payload():
def test_create_user_returns_409_when_email_already_exists():
def test_get_users_returns_403_for_unauthenticated_request():
def test_password_is_hashed_before_saving():
```

Rules:
- Always start with `test_`.
- Be descriptive — read the function name and know exactly what is being verified.
- Never use `test_works`, `test_ok`, `test_1` — these tell you nothing.

### Class Grouping (optional)

Group related tests into a class for organization. Classes must start with `Test`:

```python
class TestUserService:
    def test_creates_user_with_valid_data(self, db_session): ...
    def test_raises_conflict_for_duplicate_email(self, db_session): ...
    def test_hashes_password_on_creation(self, db_session): ...
```

Classes do not need `__init__` and should not have shared instance state.

---

## 9. Writing Guidelines

### Structure Every Test as AAA

```python
def test_get_user_returns_404_when_not_found(client):
    # Arrange
    non_existent_id = "does-not-exist-123"

    # Act
    response = client.get(f"/users/{non_existent_id}")

    # Assert
    assert response.status_code == 404
    assert response.json()["message"] == "User not found"
```

### One Behavior Per Test

- Test one behavior per function.
- Multiple `assert` statements are fine when they validate the same behavior.
- Do not test two separate behaviors in one test — split them.

### Use `@pytest.mark.parametrize` for Data-Driven Tests

Instead of duplicating tests with different inputs, parametrize:

```python
@pytest.mark.parametrize("email", [
    "notanemail",
    "@nodomain.com",
    "missing@",
    "",
])
def test_create_user_rejects_invalid_email(client, email):
    response = client.post("/users", json={"email": email, "password": "Valid1234!"})
    assert response.status_code == 422
```

### Use Factories, Not Raw Dicts

```python
# Bad — fragile, verbose, no defaults
user_data = {"id": 1, "email": "test@test.com", "name": "Test", "role": "admin"}

# Good — factory handles defaults, only override what matters
user = UserFactory.create(role="admin")
```

### Assert on Behavior, Not Implementation

```python
# Bad — tests implementation detail (internal method was called)
mock_hasher.assert_called_once()

# Good — tests observable outcome
saved_user = db_session.query(User).filter_by(email=user.email).first()
assert saved_user.password != "plaintext-password"
assert saved_user.password.startswith("$2b$")  # bcrypt hash
```

### Avoid `assert True` Anti-Patterns

```python
# Bad — always passes, tests nothing
assert response is not None
assert len(results) > 0

# Good — specific, meaningful
assert response.status_code == 200
assert len(results) == 3
assert results[0]["name"] == "expected name"
```

---

## 10. Markers & Test Selection

Define all custom markers in `pyproject.toml` under `markers`. Using `--strict-markers` ensures any undefined marker causes an immediate failure.

### Marker Strategy

```python
# Apply marker at function level
@pytest.mark.integration
def test_user_is_persisted_to_database(db_session):
    ...

# Apply marker at class level — applies to all methods
@pytest.mark.api
class TestUserEndpoints:
    def test_get_returns_200(self, client): ...
    def test_post_returns_201(self, client): ...

# Apply marker at module level — applies to all tests in the file
pytestmark = pytest.mark.integration
```

### Combining Markers

```bash
# Only unit tests
pytest -m unit

# Everything except e2e (fast feedback loop)
pytest -m "not e2e"

# Smoke tests only (post-deployment check)
pytest -m smoke

# Integration + API (no browser)
pytest -m "integration or api"
```

### Built-in Markers to Know

| Marker | Purpose |
|---|---|
| `@pytest.mark.skip(reason="...")` | Unconditionally skip a test |
| `@pytest.mark.skipif(condition, reason="...")` | Skip based on a condition |
| `@pytest.mark.xfail(reason="...")` | Expected to fail — does not break the build |
| `@pytest.mark.parametrize(...)` | Run test with multiple inputs |
| `@pytest.mark.usefixtures("fixture_name")` | Apply a fixture without it as a parameter |

---

## 11. Mocking with pytest-mock

### The `mocker` Fixture

`pytest-mock` provides the `mocker` fixture, which wraps `unittest.mock` and automatically cleans up after each test.

```python
def test_send_welcome_email_is_called_on_registration(mocker, client):
    mock_send = mocker.patch("src.services.email.send_email")

    client.post("/auth/register", json={"email": "new@user.com", "password": "Valid1234!"})

    mock_send.assert_called_once_with(
        to="new@user.com",
        subject="Welcome!",
    )
```

### Mocking External HTTP Calls with `pytest-httpx`

```python
import pytest

def test_fetches_exchange_rate_from_external_api(httpx_mock, exchange_service):
    httpx_mock.add_response(
        url="https://api.exchangerate.example/latest",
        json={"rates": {"EUR": 0.92}},
    )

    rate = exchange_service.get_rate("USD", "EUR")

    assert rate == 0.92
```

### Mocking with `responses` (for `requests`-based code)

```python
import responses

@responses.activate
def test_external_service_timeout_raises_service_error(my_service):
    responses.add(
        responses.GET,
        "https://external.api/data",
        body=ConnectionError("timeout"),
    )

    with pytest.raises(ServiceUnavailableError):
        my_service.fetch_data()
```

### What to Mock and Where

| Scenario | What to Mock | How |
|---|---|---|
| Unit test of a service | Repository, external clients | `mocker.patch` |
| Unit test with outbound HTTP | External HTTP calls only | `pytest-httpx` or `responses` |
| Integration test (service + DB) | Do NOT mock the DB | Use real test DB via fixture |
| API test | Do NOT mock internal services | Run real ASGI app via `httpx.AsyncClient` |
| E2E test | Mock only 3rd-party external services | `responses` or env-based stub service |

---

## 12. Page Object Model (POM)

POM is the mandatory design pattern for all E2E tests that interact with a UI. It separates **what a page can do** (page object) from **what a test verifies** (test file). Without it, E2E suites become a maintenance nightmare as selectors and flows get duplicated across dozens of test files.

### The Problem POM Solves

```python
# Without POM — selector duplicated in every test that needs the login form
def test_login_success(page):
    page.fill("input[name='email']", "user@test.com")
    page.fill("input[name='password']", "secret")
    page.click("button[type='submit']")
    assert page.url == "/dashboard"

def test_login_wrong_password(page):
    page.fill("input[name='email']", "user@test.com")   # duplicated
    page.fill("input[name='password']", "wrong")        # duplicated
    page.click("button[type='submit']")                 # duplicated
    assert page.locator(".error-message").is_visible()
```

If `input[name='email']` changes to `input[id='email']`, you update it in every test. That is the problem.

### The Rule

> **One page = one class. Selectors and actions live in the page object. Tests only call methods and make assertions.**

### Folder Structure for Page Objects

```
tests/
├── e2e/
│   ├── conftest.py
│   ├── pages/                        # All page objects live here
│   │   ├── __init__.py
│   │   ├── base_page.py              # Shared helpers (wait, scroll, screenshot)
│   │   ├── login_page.py
│   │   ├── dashboard_page.py
│   │   ├── users/
│   │   │   ├── users_list_page.py
│   │   │   └── user_detail_page.py
│   │   └── projects/
│   │       ├── projects_list_page.py
│   │       └── project_detail_page.py
│   └── flows/
│       ├── test_login_journey.py
│       └── test_create_project_journey.py
```

### Base Page

Every page object inherits from a `BasePage` that holds shared Playwright helpers:

```python
# tests/e2e/pages/base_page.py
from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, path: str):
        self.page.goto(f"{self.base_url}{path}")

    def wait_for_toast(self, message: str):
        self.page.locator(f"text={message}").wait_for(state="visible")

    def take_screenshot(self, name: str):
        self.page.screenshot(path=f"reports/screenshots/{name}.png")
```

### Page Object Example

```python
# tests/e2e/pages/login_page.py
from playwright.sync_api import Page, expect
from tests.e2e.pages.base_page import BasePage

class LoginPage(BasePage):
    # Locators are defined as properties — one place to update if selectors change
    @property
    def email_input(self):
        return self.page.get_by_label("Email")

    @property
    def password_input(self):
        return self.page.get_by_label("Password")

    @property
    def submit_button(self):
        return self.page.get_by_role("button", name="Sign in")

    @property
    def error_message(self):
        return self.page.get_by_role("alert")

    # Actions encapsulate multi-step interactions
    def navigate_to(self):
        self.page.goto("/login")

    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.submit_button.click()

    def login_and_expect_error(self, email: str, password: str) -> str:
        self.login(email, password)
        self.error_message.wait_for(state="visible")
        return self.error_message.inner_text()
```

### Test File Using POM

```python
# tests/e2e/flows/test_login_journey.py
import pytest
from tests.e2e.pages.login_page import LoginPage
from tests.e2e.pages.dashboard_page import DashboardPage

@pytest.mark.e2e
class TestLoginJourney:
    def test_valid_credentials_redirect_to_dashboard(self, page, test_user):
        login_page = LoginPage(page)
        dashboard_page = DashboardPage(page)

        login_page.navigate_to()
        login_page.login(test_user.email, "ValidPassword1!")

        expect(page).to_have_url("/dashboard")
        expect(dashboard_page.welcome_message).to_contain_text(test_user.name)

    def test_wrong_password_shows_error(self, page, test_user):
        login_page = LoginPage(page)

        login_page.navigate_to()
        error = login_page.login_and_expect_error(test_user.email, "wrongpassword")

        assert "Invalid credentials" in error

    def test_empty_email_shows_validation_error(self, page):
        login_page = LoginPage(page)

        login_page.navigate_to()
        login_page.submit_button.click()

        expect(login_page.email_input).to_have_attribute("aria-invalid", "true")
```

### pytest-playwright Fixture Integration

Inject page objects via fixtures so every test gets a pre-initialized object:

```python
# tests/e2e/conftest.py
import pytest
from playwright.sync_api import Page
from tests.e2e.pages.login_page import LoginPage
from tests.e2e.pages.dashboard_page import DashboardPage

@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)

@pytest.fixture
def dashboard_page(page: Page) -> DashboardPage:
    return DashboardPage(page)

@pytest.fixture
def authenticated_page(page: Page, test_user) -> Page:
    """Returns a page already logged in as test_user."""
    login = LoginPage(page)
    login.navigate_to()
    login.login(test_user.email, "ValidPassword1!")
    page.wait_for_url("/dashboard")
    return page
```

Tests then receive fully-constructed page objects:

```python
def test_user_can_create_project(authenticated_page, projects_list_page):
    projects_list_page.click_new_project()
    projects_list_page.fill_project_name("My Project")
    projects_list_page.submit()

    expect(projects_list_page.project_item("My Project")).to_be_visible()
```

### POM Rules & Guardrails

| Rule | Reason |
|---|---|
| **No assertions in page objects** | Page objects describe capabilities, not expectations. Keep `assert` and `expect` in test files. |
| **No test logic in page objects** | If a page object calls another page object's methods, you're building a flow, not a page — move it to a `flows/` helper. |
| **Prefer role/label locators over CSS/XPath** | `get_by_role`, `get_by_label`, `get_by_text` are resilient to HTML restructuring. CSS selectors break on class renames. |
| **One page object per page/component** | Do not create god objects that span multiple pages. Split complex pages into component objects. |
| **Locators are lazy** | In Playwright, locators don't query the DOM until acted on. Define them as properties, not in `__init__`. |
| **Actions return the next page object when navigation occurs** | `login()` should return a `DashboardPage` instance so tests chain naturally without raw `page.url` checks. |

### Component Objects (for reusable UI pieces)

For UI components shared across pages (nav bar, modal, data table), create component objects:

```python
# tests/e2e/pages/components/data_table.py
class DataTable:
    def __init__(self, page, locator):
        self.table = page.locator(locator)

    def row_count(self) -> int:
        return self.table.locator("tbody tr").count()

    def cell(self, row: int, col: int):
        return self.table.locator(f"tbody tr:nth-child({row}) td:nth-child({col})")

    def click_row(self, row: int):
        self.table.locator(f"tbody tr:nth-child({row})").click()
```

Compose them into page objects:

```python
class UsersListPage(BasePage):
    @property
    def users_table(self) -> DataTable:
        return DataTable(self.page, "[data-testid='users-table']")
```

---

## 13. Guardrails — What NOT To Do

### Never Do These

| Anti-Pattern | Why It's Harmful |
|---|---|
| **Shared mutable state between tests** | Tests pass or fail depending on execution order. Extremely hard to debug. Use function-scoped fixtures. |
| **`pytest.mark.skip` without a linked issue** | Skipped tests rot silently. Always add `reason="issue #123"` and fix them. |
| **`time.sleep()` in tests** | Makes tests slow and still flaky. Use `pytest-asyncio` `await`, polling helpers, or proper async waits. |
| **Testing private methods directly** | Tests internal implementation. Refactoring breaks tests even when behavior is unchanged. |
| **Assertions inside fixtures** | Confusing error output. Fixtures set up state; tests do assertions. |
| **Using production data in tests** | PII risk and non-reproducible tests. Always use `factory_boy` + `Faker`. |
| **Mocking the system under test** | If you mock it, you're testing the mock, not the code. |
| **`pytest.ini` `filterwarnings = ignore`** | Hides real deprecation warnings that will become errors. Fix warnings, don't silence them. |
| **Session-scoped DB fixture with no cleanup** | Data bleeds between test files. Always pair session fixtures with explicit cleanup. |
| **Over-mocking in integration tests** | Defeats the purpose. Integration tests exist to test real interactions with the DB and service layer. |
| **`autouse=True` on expensive fixtures** | Runs setup/teardown for every test even when not needed. Only use `autouse` for lightweight, universal concerns (e.g., resetting env vars). |

### Flakiness Zero-Tolerance Policy

- Any test that fails intermittently **must be fixed or deleted** before merging.
- Do not use `pytest-rerunfailures` (`--reruns`) to mask flakiness in your own code — use it only for genuinely unreliable external dependencies (third-party APIs, network calls).
- Randomize test order with `pytest-randomly` to catch order-dependent failures early.

---

## 14. Test Data Management

### Principles

- **All test data is synthetic.** Never copy production data into test environments.
- **Tests own their data.** Each test creates what it needs and tears it down after.
- **No shared mutable seed data between tests** unless it is genuinely static reference data (e.g., country codes, roles).

### factory_boy — Model Factories

```python
# tests/factories/user_factory.py
import factory
from factory.faker import Faker
from src.models import User

class UserFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = User
        sqlalchemy_session_persistence = "commit"

    id = factory.LazyFunction(lambda: str(uuid.uuid4()))
    email = Faker("email")
    name = Faker("name")
    role = "member"
    password_hash = factory.LazyFunction(lambda: bcrypt.hash("TestPassword1!"))

    class Params:
        admin = factory.Trait(role="admin")
```

Usage:

```python
def test_admin_can_delete_any_user(db_session, client):
    admin = UserFactory.create(role="admin")      # explicit override
    target = UserFactory.create()                  # defaults
    # or use a Trait:
    admin = UserFactory.create(admin=True)
```

### Database Reset Strategies

| Strategy | When to Use | How in pytest |
|---|---|---|
| **Transaction rollback** | Integration tests. Fast, no data leakage. | `db_session` fixture wraps each test in a transaction and rolls back in teardown. |
| **Truncate + reseed** | When transaction rollback isn't possible (e.g., DDL in tests). | `autouse` fixture at module scope that truncates tables before the suite runs. |
| **Testcontainers** | Best isolation. DB spun up fresh per test session. | `testcontainers-python` in a session-scoped fixture. |
| **Isolated schema per worker** | Parallel runs with `pytest-xdist`. | Each `xdist` worker gets its own DB schema; scope cleanup to the worker. |

### Using `Faker` for Synthetic Data

```python
from faker import Faker

fake = Faker()

def make_user_payload(**overrides):
    return {
        "email": fake.unique.email(),
        "name": fake.name(),
        "password": "TestPassword1!",
        **overrides,
    }
```

Always use `fake.unique.*` for fields with unique constraints to prevent collisions.

---

## 15. Environment Strategy

### Environments

| Environment | Purpose | Test Types Allowed |
|---|---|---|
| **Local (dev)** | Developer machine | Unit, Integration, API, E2E |
| **CI** | Pull request validation | Unit, Integration, API, E2E (headless) |
| **Staging** | Pre-release validation | E2E, Smoke tests, Performance (light) |
| **Production** | Live system | Smoke tests / synthetic monitoring only |

### Environment Variables

- Never hardcode credentials or URLs in test files.
- Use `.env.test` for local configuration, loaded automatically by `pytest-dotenv`.
- CI reads from secret variables injected by the pipeline.
- All test config is read via `os.environ` — never from application config objects directly.

```bash
# .env.test
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/myapp_test
JWT_SECRET=test-secret-not-for-production
MAIL_HOST=localhost
MAIL_PORT=1025
APP_ENV=test
```

### Accessing Config in Tests

```python
# tests/conftest.py
import os
import pytest

@pytest.fixture(scope="session")
def db_url():
    return os.environ["DATABASE_URL"]
```

---

## 16. CI/CD Integration

### Pipeline Stages

```
PR Opened
  │
  ├── Lint (ruff / flake8)            (fail fast, < 30s)
  ├── Type Check (mypy)               (< 60s)
  ├── Unit Tests                      pytest -m unit --cov (< 2 min)
  ├── Integration Tests               pytest -m integration (< 5 min, with DB service)
  ├── API Tests                       pytest -m api (< 3 min, with test server)
  └── Coverage Gate                   fail if below threshold

Merge to Main / Release Branch
  │
  ├── All of the above
  ├── E2E Tests                       pytest -m e2e (headless Playwright, < 15 min)
  └── Security Scan                   pip audit + Bandit

Nightly
  └── Performance Tests               locust headless run
```

### GitHub Actions Example

```yaml
- name: Run unit and integration tests
  run: |
    pytest -m "unit or integration" \
      --cov=src \
      --cov-report=xml \
      --junitxml=reports/junit.xml \
      -n auto
  env:
    DATABASE_URL: ${{ secrets.TEST_DATABASE_URL }}

- name: Upload coverage
  uses: codecov/codecov-action@v4
  with:
    files: coverage.xml
```

### Rules

- Unit and integration tests must pass before any PR can merge — no exceptions.
- E2E tests run on merge to main or on a schedule — not on every PR.
- Never use `--ignore-glob` or `--deselect` to hide failing tests in CI.
- Never set `--exitfirst` (`-x`) in CI config — let all tests run and report all failures.

### Parallelization with `pytest-xdist`

```bash
# Auto-detect number of workers
pytest -n auto

# Fixed number of workers
pytest -n 4

# Each worker gets a unique DB schema (requires fixture coordination)
pytest -n 4 --dist=loadscope
```

Use `--dist=loadscope` for integration tests so that tests within the same module share a worker (and thus the same DB transaction context).

---

## 17. Coverage Thresholds

Coverage is a signal, not a goal. Do not chase 100% — aim for coverage of meaningful paths.

### Recommended Minimums

| Test Type | Minimum Coverage |
|---|---|
| Unit (lines) | 80% |
| Unit (branches) | 75% |
| Integration (critical paths) | 100% of defined critical flows |
| API endpoints | 100% of documented endpoints have at least one test |

### Enforcement via `pyproject.toml`

```toml
[tool.coverage.report]
fail_under = 80
show_missing = true
exclude_lines = [
    "pragma: no cover",
    "if TYPE_CHECKING:",
    "raise NotImplementedError",
    "@(abc\\.)?abstractmethod",
]
```

Run with:

```bash
pytest --cov=src --cov-report=term-missing --cov-fail-under=80
```

### What Coverage Doesn't Tell You

- High coverage with weak assertions is meaningless.
- 60% coverage with strong assertions beats 90% with `assert True`.
- Coverage counts lines executed — not correctness or edge case coverage.
- Exclude generated code, migrations, and type stubs from coverage reports.

---

## 18. Reporting & Observability

### Local Development

```bash
# Verbose output — see each test name
pytest -v

# Show locals on failure (very helpful for debugging)
pytest -l

# Stop on first failure
pytest -x

# Re-run only the last failed tests
pytest --lf

# Re-run failed tests first, then the rest
pytest --ff
```

### CI Reports

- Generate JUnit XML for CI dashboard integration:
  ```bash
  pytest --junitxml=reports/junit.xml
  ```
- Generate HTML coverage reports as CI artifacts:
  ```bash
  pytest --cov=src --cov-report=html:reports/coverage
  ```
- Upload to Codecov or similar for trend tracking.

### E2E Reports (pytest-playwright)

- Enable trace on failure in `pytest.ini`:
  ```toml
  [tool.pytest.ini_options]
  # playwright traces
  addopts = ["--tracing=retain-on-failure"]
  ```
- Save `playwright-traces/` as a CI artifact for post-mortem debugging.
- Screenshots are captured automatically by `pytest-playwright` on failure.

### Metrics to Track Over Time

| Metric | Why It Matters |
|---|---|
| Total test count | Growing suite = growing confidence |
| Test execution time | Slowing suite = needs optimization |
| Flakiness rate | Non-zero rate = trust erosion |
| Coverage trend | Dropping coverage = untested changes shipping |
| Test failure rate on main | Should be zero |

---

## 19. Maintenance & Governance

### Who Owns Tests

- Every feature PR must include tests for the new behavior.
- Bug fixes must include a regression test that reproduces the bug before the fix.
- Test code is production code — it gets reviewed with the same scrutiny in PR review.

### Test Review Checklist (for PRs)

- [ ] New behavior has unit tests covering the happy path and key error branches.
- [ ] New endpoints have API contract tests (happy path, auth failure, invalid input).
- [ ] No `pytest.mark.skip` without a linked issue in `reason=`.
- [ ] No hardcoded IDs, emails, or passwords — factories and `Faker` used instead.
- [ ] Tests are deterministic — no `time.sleep()`, no order dependencies.
- [ ] Test function names clearly state the expected behavior.
- [ ] Fixtures clean up after themselves (rollback, teardown yield).
- [ ] No production data used.
- [ ] Coverage thresholds still pass.
- [ ] New markers are registered in `pyproject.toml`.

### Dealing with Broken Tests

1. **Never comment out a failing test to make the build pass.** Fix the code or the test.
2. If a test is legitimately no longer relevant, delete it and document why in the PR description.
3. If a test reveals a real bug, fix the bug — do not adjust the assertion to match broken behavior.
4. Use `@pytest.mark.xfail(strict=True, reason="issue #123")` for known bugs — it keeps the test alive and will fail the build the moment the bug is fixed, prompting you to remove the mark.

### Periodic Audit (Monthly or Per Release)

- Review all `pytest.mark.skip` tests older than one sprint — fix or delete.
- Review test execution time — any test taking > 10s needs investigation.
- Check `pytest-randomly` failure logs — any test that only fails in a specific order is hiding a state leak.
- Verify coverage thresholds are still appropriate as the codebase grows.
- Run `pip audit` and update `requirements-test.txt` dependencies.

---

## Quick Reference — Test Decision Tree

```
Are you testing a pure function or isolated logic?
  └── YES → Unit test (@pytest.mark.unit)
             Mock all external dependencies with mocker.patch

Are you testing how two real components interact (e.g., service + DB)?
  └── YES → Integration test (@pytest.mark.integration)
             Use real DB via db_session fixture with transaction rollback

Are you testing an HTTP endpoint's shape, auth, and status codes?
  └── YES → API test (@pytest.mark.api)
             Use httpx.AsyncClient with real ASGI app

Are you testing a full user journey through the UI or full stack?
  └── YES → E2E test (@pytest.mark.e2e, only for critical flows)
             Use pytest-playwright

Are you testing the same logic with many different inputs?
  └── YES → Add @pytest.mark.parametrize to an existing test

Are you testing system behavior under load?
  └── YES → Performance test — Locust script, run separately, not on every PR
```

---

*This document is a living standard. Update it when conventions change or new tooling is adopted.*

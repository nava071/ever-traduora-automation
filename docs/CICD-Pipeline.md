# CI/CD Pipeline Documentation - Ever Traduora Test Automation

## 1. Pipeline Overview

This document describes the Continuous Integration and Continuous Testing pipeline for Ever Traduora application testing.

## 2. Pipeline Architecture

```mermaid
flowchart TD
    subgraph "Developer Local Environment"
        A[Write Tests] --> B[Run Tests Locally]
        B --> C{Tests Pass?}
        C -->|Yes| D[Commit Changes]
        C -->|No| A
    end

    subgraph "Git Repository"
        D --> E[Push to GitHub]
        E --> F[Pull Request Created]
        F --> G[Merge to Main/Develop]
    end

    subgraph "GitHub Actions CI/CD"
        E --> H[CI Pipeline Trigger]
        G --> H
        H --> I[Checkout Code]
        I --> J[Setup Python]
        J --> K[Install Dependencies]
        K --> L[Start Traduora + Mailpit Services]
        L --> M[Wait for App Ready]
        M --> N[Run Smoke Tests]
        N --> O[Run Regression Tests]
        O --> P[Generate HTML Reports]
        P --> Q[Upload Artifacts]
        Q --> R{All Tests Pass?}
        R -->|Yes| S[Deployment Ready]
        R -->|No| T[Notify Failure]
    end

    subgraph "Notification & Reporting"
        Q --> U[Slack Notification]
        P --> V[Test Report Published]
        T --> U
    end

    subgraph "Artifact Storage"
        P --> W[HTML Reports - 30 days]
        W --> X[Screenshots on Failure]
    end
```

## 3. Pipeline Stages

### Stage 1: Local Development
```mermaid
sequenceDiagram
    participant Dev as Developer
    participant Local as Local Machine
    participant App as Traduora App
    participant Mail as Mailpit

    Dev->>Local: Write test case
    Local->>Local: Run pytest -m smoke
    Local->>App: Execute UI interactions
    App-->>Local: Response
    Local->>Local: Generate test report
    Local-->>Dev: Test results + screenshots
```

### Stage 2: CI Pipeline
```mermaid
gantt
    title CI Pipeline Stages (Approximate Timeline)
    dateFormat  X
    axisFormat %s

    section Setup
    Checkout Code          :a1, 0, 5
    Setup Python           :a2, 5, 10
    Install Dependencies   :a3, 10, 25
    Install Browsers       :a4, 25, 40

    section Application
    Start Services         :b1, 40, 45
    Wait for App Ready     :b2, 45, 60

    section Testing
    Smoke Tests- Chrome    :c1, 60, 90
    Smoke Tests- Firefox   :c2, 60, 90
    Regression Tests       :c3, 90, 180

    section Reporting
    Generate Reports       :d1, 180, 190
    Upload Artifacts       :d2, 190, 200
    Send Notifications     :d3, 200, 210
```

## 4. Test Execution Flow

```mermaid
flowchart LR
    subgraph "Test Execution"
        A[pytest trigger] --> B{Test Type}
        B -->|smoke| C[Run @smoke tests]
        B -->|regression| D[Run @regression tests]
        B -->|all| E[Run all tests]
    end

    subgraph "Per Test"
        C --> F[Load Page]
        D --> F
        E --> F
        F --> G[Interact with UI]
        G --> H{Assertion Pass?}
        H -->|Yes| I[Pass + Screenshot]
        H -->|No| J[Fail + Screenshot + Video]
    end

    subgraph "Results"
        I --> K[Test Report HTML]
        J --> K
        K --> L{Coverage %}
        L -->|>80%| M[✅ Green Build]
        L -->|<80%| N[⚠️ Review Needed]
    end
```

## 5. Branch Strategy

```mermaid
gitGraph
    commit id: "main"
    branch develop
    checkout develop
    commit id: "feature-start"
    commit id: "add-login-tests"
    branch feature/login-tests
    checkout feature/login-tests
    commit id: "fix-test-locators"
    commit id: "add-validation-tests"
    checkout develop
    merge feature/login-tests id: "merge-login"
    commit id: "add-project-tests"
    checkout main
    merge develop id: "release-v1.0"
```

## 6. Test Categories & Execution Matrix

| Category | Markers | Frequency | Browsers | Duration |
|----------|---------|-----------|----------|----------|
| Smoke | `@smoke` | Every push | Chromium, Firefox, WebKit | ~5 min |
| Regression | `@regression` | Nightly/PR merge | Chromium, Firefox, WebKit | ~20 min |
| Sanity | `@sanity` | On-demand | Chromium only | ~3 min |
| Security | `@security` | Weekly | Chromium only | ~10 min |
| API | `@api` | Every push | N/A (no browser) | ~2 min |

## 7. Environment Configuration

### Local Environment
- **Application**: http://localhost:8081
- **Mailpit**: http://localhost:8025
- **Browser**: Chromium (headed for debugging)

### CI Environment
- **Application**: Docker container (port 8080)
- **Mailpit**: Docker container (port 8025)
- **Browser**: Headless (Chromium, Firefox, WebKit)

## 8. Artifacts & Outputs

| Artifact | Location | Retention |
|----------|----------|-----------|
| HTML Reports | `reports/report-{browser}.html` | 30 days |
| Screenshots | `screenshots/` | 30 days |
| Videos | `test-results/` | 7 days |
| Test Logs | `test-results/` | 30 days |

## 9. Running Tests Locally

```bash
# Run smoke tests
pytest tests/ -m smoke --browser chromium

# Run regression tests
pytest tests/ -m regression --browser chromium

# Run specific test
pytest tests/test_login.py::TestLoginPage::test_login_with_valid_credentials

# Run with HTML report
pytest tests/ -m smoke --html=reports/report.html --self-contained-html

# Run in headless mode
pytest tests/ -m smoke --browser chromium -- --headed=False

# Parallel execution
pytest tests/ -m smoke -n auto
```

## 10. Troubleshooting

| Issue | Solution |
|-------|----------|
| Element not found | Wait for networkidle, increase timeout |
| Tests timeout | Increase page.wait_for timeout |
| Screenshots blank | Add time.sleep() before screenshot |
| App not ready | Check Docker containers running |

---

*Last Updated: April 2, 2026*
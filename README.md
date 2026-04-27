# Ever Traduora Test Automation

Web automation test suite for [Ever Traduora](https://github.com/ever-co/ever-traduora) - Open Source Translation Management Platform.

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Docker (for running Traduora app locally)
- Git (for version control)

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd ever-traduora-automation

# Create virtual environment (optional)
python -m venv venv
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install --with-deps chromium
```

### Start the Application

```bash
# Start Traduora using Docker Compose
cd ../ever-traduora
docker-compose up -d

# Verify application is running
curl http://localhost:8081/login
```

### Run Tests

```bash
# Run smoke tests
pytest tests/ -m smoke --browser chromium

# Run all tests
pytest tests/ --browser chromium

# Run specific test file
pytest tests/test_login.py --browser chromium

# Run with HTML report
pytest tests/ -m smoke --browser chromium --html=reports/report.html --self-contained-html

# Run in headless mode
pytest tests/ -m smoke --browser chromium -- --headed=False
```

## 📁 Project Structure

```
ever-traduora-automation/
├── .github/
│   └── workflows/
│       └── ci-cd.yml           # GitHub Actions workflow
├── config/                      # Configuration files
├── docs/
│   └── CICD-Pipeline.md        # CI/CD pipeline documentation
├── explore/                     # Application exploration screenshots
│   └── screenshots/
├── reports/                     # Test reports output
├── screenshots/                 # Failure screenshots
├── tests/
│   ├── __init__.py
│   ├── helpers.py              # Test helper functions
│   └── test_login.py           # Login test suite
├── .env                         # Environment variables (gitignored)
├── .env.example                 # Environment template
├── conftest.py                  # Pytest configuration & fixtures
├── COMMANDS_TRACKER.md          # All commands executed
├── pytest.ini                   # Pytest configuration
├── requirements.txt             # Python dependencies
├── README.md                    # This file
└── .gitignore                   # Git ignore rules
```

## 🧪 Test Configuration

### Environment Variables (`.env`)

| Variable | Description | Default |
|----------|-------------|---------|
| `BASE_URL` | Application URL | http://localhost:8081 |
| `MAILPIT_URL` | Mailpit email UI URL | http://localhost:8025 |
| `ADMIN_EMAIL` | Admin account email | local.admin@ever.co |
| `ADMIN_PASSWORD` | Admin account password | sTr0ngP@ssw0rd!2025 |
| `BROWSER` | Default browser | chromium |
| `HEADLESS` | Run browser headless | False |

### Test Markers

| Marker | Description | Use Case |
|--------|-------------|----------|
| `@smoke` | Critical path tests | Every commit |
| `@regression` | Full test coverage | Before releases |
| `@sanity` | Basic functionality | Quick checks |
| `@api` | API tests | Backend validation |
| `@ui` | UI tests | Frontend validation |
| `@security` | Security tests | Vulnerability checks |

### Running by Marker

```bash
# Smoke tests only
pytest tests/ -m smoke

# Regression tests only
pytest tests/ -m regression

# Exclude slow tests
pytest tests/ -m "not slow"

# Multiple markers
pytest tests/ -m "smoke or sanity"
```

## 🔧 CLI Reference

### Basic Commands

```bash
# Run with verbose output
pytest -v

# Show print statements
pytest -s

# Stop on first failure
pytest -x

# Run tests in parallel (n workers)
pytest -n auto

# Run with specific browser
pytest --browser chromium
pytest --browser firefox
pytest --browser webkit

# Generate JUnit XML for CI
pytest --junitxml=reports/results.xml
```

### Debug Commands

```bash
# Open browser and pause execution
pytest --browser chromium --headed --slowmo 1000

# Trace test execution
pytest --browser chromium --trace

# Show all available markers
pytest --markers
```

## 🔄 CI/CD Pipeline

The project includes a GitHub Actions workflow:
- **Trigger**: Push to main/develop, Pull Requests, Manual dispatch
- **Browsers**: Chromium, Firefox, WebKit (parallel)
- **Services**: Traduora app + Mailpit as Docker containers
- **Reports**: HTML reports + screenshots on failure
- **Retention**: 30 days for artifacts

See [docs/CICD-Pipeline.md](docs/CICD-Pipeline.md) for detailed documentation.

## 📊 Reports

After running tests:
```bash
# View HTML report
start reports/report.html  # Windows
open reports/report.html   # Mac/Linux
```

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| `playwright not found` | Run `pip install playwright` |
| Browser not installed | Run `playwright install chromium` |
| App connection refused | Verify Traduora is running: `docker ps` |
| Element not found | Increase timeout, wait for selector |
| Tests timing out | Add `--timeout=60000` |

## 📝 Command Tracking

All commands executed during development are tracked in [COMMANDS_TRACKER.md](COMMANDS_TRACKER.md).

## 🔗 Links

- [Ever Traduora](https://github.com/ever-co/ever-traduora)
- [Application](http://localhost:8081)
- [Mailpit UI](http://localhost:8025)
- [API Docs](http://localhost:8081/api-docs)

## ⚖️ License

This automation suite is part of the Ever Traduora project.

---

*Created: April 2, 2026*
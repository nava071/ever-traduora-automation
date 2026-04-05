# Ever Traduora Automation

Automated testing and integration for Traduora.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure environment:
   ```bash
   copy .env.example .env
   ```

3. Install Playwright browsers:
   ```bash
   playwright install
   ```

## Project Structure

- `pages/` - Page Object Model files
- `tests/` - Test cases
- `utils/` - Utility functions

## Running Tests

```bash
pytest
```


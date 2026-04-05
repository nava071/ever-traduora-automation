# Ever Traduora Automation

Automated testing and integration for Traduora.

## Setup

1. Install dependencies:
   `ash
   pip install -r requirements.txt
   ``n
2. Configure environment:
   `ash
   copy .env.example .env
   ``n
3. Install Playwright browsers:
   `ash
   playwright install
   ``n
## Project Structure

- pages/ - Page Object Model files
- 	ests/ - Test cases
- utils/ - Utility functions

## Running Tests

`ash
pytest
`

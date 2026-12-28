# PAT Task-17: Zen Portal Login Automation

Python, Playwright, Pytest, Page Object Model, explicit waits and pytest-html.

## Setup
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    playwright install chromium
    cp .env.example .env      # add your Zen Portal email and password

## Run
    pytest --headed

The HTML report is written to `reports/report.html`.

## Structure
- `pages/` page objects (BasePage, LoginPage, DashboardPage)
- `tests/test_zen_portal.py` successful and unsuccessful login, input boxes, submit, logout
- `conftest.py` fixtures
- `config.py` settings

Selenium is installed only for its exception classes; the browser is driven by Playwright.

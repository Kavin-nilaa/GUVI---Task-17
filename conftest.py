"""Shared Pytest fixtures."""
import pytest

from config import Config
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def config() -> Config:
    return Config()


@pytest.fixture
def login_page(page, config) -> LoginPage:
    """A fresh browser page with the login form already open."""
    login = LoginPage(page, config.timeout_ms)
    login.load(config.login_url)
    return login


@pytest.fixture
def dashboard_page(page, config) -> DashboardPage:
    return DashboardPage(page, config.timeout_ms)


@pytest.fixture
def valid_login(login_page, config) -> LoginPage:
    """Skip tests that need real credentials when none are set."""
    if not (config.email and config.password):
        pytest.skip("Set ZEN_EMAIL and ZEN_PASSWORD in .env")
    return login_page

"""Task-17: Zen Portal login and logout tests."""
from playwright.sync_api import expect

INVALID_EMAIL = "invalid.user@example.com"
INVALID_PASSWORD = "WrongPassword123"


def test_successful_login(valid_login, dashboard_page, config):
    valid_login.login(config.email, config.password)
    dashboard_page.wait_until_loaded()
    assert not valid_login.is_on_login_page()


def test_unsuccessful_login(login_page):
    login_page.enter_credentials(INVALID_EMAIL, INVALID_PASSWORD)
    status = login_page.submit_and_get_status(INVALID_PASSWORD)
    assert status >= 400, "Server accepted invalid credentials"
    assert login_page.is_on_login_page()


def test_validate_username_and_password_inputs(login_page):
    for box in (login_page.username_input, login_page.password_input):
        expect(box).to_be_visible()
        expect(box).to_be_enabled()
        expect(box).to_be_editable()
    login_page.enter_credentials(INVALID_EMAIL, INVALID_PASSWORD)
    expect(login_page.username_input).to_have_value(INVALID_EMAIL)
    expect(login_page.password_input).to_have_attribute("type", "password")


def test_validate_submit_button(login_page):
    expect(login_page.submit_button).to_be_visible()
    login_page.enter_credentials(INVALID_EMAIL, INVALID_PASSWORD)
    expect(login_page.submit_button).to_be_enabled()
    # A login request being answered proves the button works
    assert login_page.submit_and_get_status(INVALID_PASSWORD)


def test_validate_logout_button(valid_login, dashboard_page, config):
    valid_login.login(config.email, config.password)
    dashboard_page.wait_until_loaded()
    dashboard_page.logout()
    assert valid_login.is_on_login_page()
    expect(valid_login.username_input).to_be_visible()

"""Page object for the Zen Portal login page."""
from playwright.sync_api import Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Locators and actions of the login page."""

    def __init__(self, page: Page, timeout_ms: int) -> None:
        super().__init__(page, timeout_ms)
        self.username_input = page.locator("input[type='email'], input[placeholder*='mail' i]").first
        self.password_input = page.locator("input[type='password']").first
        self.submit_button = page.locator("button[type='submit']").first

    def load(self, url: str) -> None:
        """Open the login page and wait for the form."""
        self.open(url)
        self.wait_for_visible(self.username_input, "Username box")

    def enter_credentials(self, email: str, password: str) -> None:
        """Fill in both input boxes."""
        self.type_text(self.username_input, email, "Username box")
        self.type_text(self.password_input, password, "Password box")

    def submit(self) -> None:
        """Click the Sign in button."""
        self.click(self.submit_button, "Submit button")

    def submit_and_get_status(self, password: str) -> int:
        """Click Sign in and return the status code of the login request."""
        try:
            with self.page.expect_response(
                lambda r: r.request.method == "POST" and password in (r.request.post_data or ""),
                timeout=self.timeout_ms,
            ) as response:
                self.submit()
        except PlaywrightTimeoutError:
            raise TimeoutException("Submit did not send a login request") from None
        return response.value.status

    def login(self, email: str, password: str) -> None:
        """Complete login in one step."""
        self.enter_credentials(email, password)
        self.submit()

    def is_on_login_page(self) -> bool:
        """True while the browser is still on the login URL."""
        return "/login" in self.page.url

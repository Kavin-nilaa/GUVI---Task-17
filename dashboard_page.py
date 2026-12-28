"""Page object for the page shown after login."""
import re

from playwright.sync_api import Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage


class DashboardPage(BasePage):
    """Locators and actions available after login."""

    def __init__(self, page: Page, timeout_ms: int) -> None:
        super().__init__(page, timeout_ms)
        self.profile_icon = page.locator("#profile-click-icon, img[alt*='profile' i]").first
        self.logout_option = page.get_by_text(re.compile(r"^\s*log\s?out\s*$", re.IGNORECASE)).first

    def wait_until_loaded(self) -> None:
        """Explicit wait until the browser leaves the login page."""
        try:
            self.page.wait_for_url(lambda url: "/login" not in url, timeout=self.timeout_ms)
        except PlaywrightTimeoutError:
            raise TimeoutException("Dashboard did not load after login") from None

    def logout(self) -> None:
        """Open the profile menu and log out."""
        self.wait_for_visible(self.profile_icon, "Profile icon")
        self.page.keyboard.press("Escape")  # close any welcome pop-up
        self.click(self.profile_icon, "Profile icon")
        self.click(self.logout_option, "Logout button")
        try:
            self.page.wait_for_url("**/login**", timeout=self.timeout_ms)
        except PlaywrightTimeoutError:
            raise TimeoutException("Login page did not return after logout") from None

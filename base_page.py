"""Common actions shared by all page objects."""
from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import Locator, Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from selenium.common.exceptions import (
    ElementNotInteractableException,
    TimeoutException,
    WebDriverException,
)


class BasePage:
    """Parent class: explicit waits and exception handling.

    Playwright errors are re-raised as Selenium exception types, as the task asks
    for them. "from None" keeps typed values (passwords) out of the HTML report.
    """

    def __init__(self, page: Page, timeout_ms: int) -> None:
        self.page = page
        self.timeout_ms = timeout_ms

    def open(self, url: str) -> None:
        """Navigate to a URL."""
        try:
            self.page.goto(url, timeout=self.timeout_ms)
        except PlaywrightError:
            raise WebDriverException(f"Could not open {url}") from None

    def wait_for_visible(self, locator: Locator, name: str) -> Locator:
        """Explicit wait until the element is visible."""
        try:
            locator.wait_for(state="visible", timeout=self.timeout_ms)
        except PlaywrightTimeoutError:
            raise TimeoutException(f"{name} was not visible in time") from None
        return locator

    def click(self, locator: Locator, name: str) -> None:
        """Wait for an element, then click it."""
        element = self.wait_for_visible(locator, name)
        try:
            element.click(timeout=self.timeout_ms)
        except PlaywrightError:
            raise ElementNotInteractableException(f"Could not click {name}") from None

    def type_text(self, locator: Locator, text: str, name: str) -> None:
        """Wait for an input box, then fill it."""
        element = self.wait_for_visible(locator, name)
        try:
            element.fill(text, timeout=self.timeout_ms)
        except PlaywrightError:
            raise ElementNotInteractableException(f"Could not type in {name}") from None

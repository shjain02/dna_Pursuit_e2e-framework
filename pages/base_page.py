
from __future__ import annotations

from playwright.sync_api import Locator, Page


class BasePage:
    

    def __init__(self, page: Page) -> None:
        self.page = page
        self.default_timeout_ms = 30_000

    def _locators_for_xpath(self, xpath: str) -> Locator:
        return self.page.locator(f"xpath={xpath}")

    def first_visible(self, xpath: str) -> Locator:
        
        all_nodes = self._locators_for_xpath(xpath)
        count = all_nodes.count()
        for i in range(count):
            nth = all_nodes.nth(i)
            try:
                if nth.is_visible(timeout=500):
                    return nth
            except Exception:
                continue
        
        return self.page.locator(f"xpath={xpath}").locator("visible=true").first

    def click_first_visible(self, xpath: str) -> None:
        self.first_visible(xpath).click()

    def fill_first_visible(self, xpath: str, text: str) -> None:
        loc = self.first_visible(xpath)
        loc.click()
        loc.fill(text)


from __future__ import annotations

from playwright.sync_api import Page

from pages.base_page import BasePage


class LogoutPage(BasePage):
    XP_USER_PROFILE_TRIGGER = (
        "//div[contains(@class, 'user-profile-trigger') and contains(@class, 'false')]"
    )
    XP_LOGOUT = "//span[text()='Logout']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def logout_via_profile_menu(self) -> None:
        self.page.locator(f"xpath={self.XP_USER_PROFILE_TRIGGER}").first.click()
        self.page.locator(f"xpath={self.XP_LOGOUT}").first.click()

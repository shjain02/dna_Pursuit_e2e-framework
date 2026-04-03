
from __future__ import annotations

from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class DashboardPage(BasePage):
    XP_ALL = "//span[@class='sc-eeDRCX bEezqN'][text()='All']"
    XP_NEW = "//span[@class='sc-eeDRCX bEezqN'][text()='New']"
    XP_IN_PROGRESS = "//span[@class='sc-eeDRCX bEezqN'][text()='In Progress']"
    XP_CANCELLED = "//span[@class='sc-eeDRCX bEezqN'][text()='Cancelled']"
    XP_WON = "//span[@class='sc-eeDRCX bEezqN'][text()='Won']"
    XP_DEFERRED = "//span[@class='sc-eeDRCX bEezqN'][text()='Deferred']"

    # Count next to each category (card count)
    XP_COUNT_ALL = (
        '//div[@class="sc-bXCLTF YKHig" and .//span[@class="sc-eeDRCX bEezqN" and text()="All"]]'
        '//span[@class="sc-jsJBEQ bfdVVJ"]'
    )
    XP_COUNT_NEW = (
        '//div[@class="sc-bXCLTF YKHig" and .//span[@class="sc-eeDRCX bEezqN" and text()="New"]]'
        '//span[@class="sc-jsJBEQ bfdVVJ"]'
    )
    XP_COUNT_IN_PROGRESS = (
        '//div[@class="sc-bXCLTF YKHig" and .//span[@class="sc-eeDRCX bEezqN" and text()="In Progress"]]'
        '//span[@class="sc-jsJBEQ bfdVVJ"]'
    )
    XP_COUNT_CANCELLED = (
        '//div[@class="sc-bXCLTF YKHig" and .//span[@class="sc-eeDRCX bEezqN" and text()="Cancelled"]]'
        '//span[@class="sc-jsJBEQ bfdVVJ"]'
    )
    XP_COUNT_WON = (
        '//div[@class="sc-bXCLTF YKHig" and .//span[@class="sc-eeDRCX bEezqN" and text()="Won"]]'
        '//span[@class="sc-jsJBEQ bfdVVJ"]'
    )
    XP_COUNT_DEFERRED = (
        '//div[@class="sc-bXCLTF YKHig" and .//span[@class="sc-eeDRCX bEezqN" and text()="Deferred"]]'
        '//span[@class="sc-jsJBEQ bfdVVJ"]'
    )

    XP_APPS = "//button[@aria-label='Apps']"
    XP_NOTIFICATIONS = "//button[@aria-label='Notifications']"
    XP_EXPAND_MENU = "//button[@aria-label='Expand menu']"
    XP_COLLAPSE_MENU = "//button[@aria-label='Collapse menu']"
    XP_SIDE_DEMAND_PURSUITS = "//button[@aria-label='Demand Pursuits']"
    XP_SIDE_CREATE_PURSUIT = "//button[@aria-label='Create Pursuit']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def category_xpaths(self) -> list[tuple[str, str]]:
        return [
            ("All", self.XP_ALL),
            ("New", self.XP_NEW),
            ("In Progress", self.XP_IN_PROGRESS),
            ("Cancelled", self.XP_CANCELLED),
            ("Won", self.XP_WON),
            ("Deferred", self.XP_DEFERRED),
        ]

    def count_xpaths(self) -> list[tuple[str, str]]:
        return [
            ("All", self.XP_COUNT_ALL),
            ("New", self.XP_COUNT_NEW),
            ("In Progress", self.XP_COUNT_IN_PROGRESS),
            ("Cancelled", self.XP_COUNT_CANCELLED),
            ("Won", self.XP_COUNT_WON),
            ("Deferred", self.XP_COUNT_DEFERRED),
        ]

    def assert_six_categories_visible(self) -> None:
        for name, xpath in self.category_xpaths():
            loc = self.first_visible(xpath)
            expect(loc).to_be_visible(timeout=self.default_timeout_ms)

    def read_and_print_category_counts(self) -> None:
        for name, xpath in self.count_xpaths():
            loc = self.first_visible(xpath)
            expect(loc).to_be_visible(timeout=self.default_timeout_ms)
            text = loc.inner_text().strip()
            print(f"[Dashboard] Category '{name}' count: {text}")

    def click_apps(self) -> None:
        self.page.locator(self.XP_APPS).first.click()

    def click_notifications(self) -> None:
        self.page.locator(self.XP_NOTIFICATIONS).first.click()

    def assert_apps_and_notifications_visible(self) -> None:
        expect(self.page.locator(self.XP_APPS).first).to_be_visible()
        expect(self.page.locator(self.XP_NOTIFICATIONS).first).to_be_visible()

    def expand_side_menu(self) -> None:
        """Click Expand only if that control is visible (menu may already be open)."""
        loc = self.page.locator(self.XP_EXPAND_MENU)
        if loc.count() > 0 and loc.first.is_visible():
            loc.first.click()

    def assert_side_menu_three_options(self) -> None:
        self.expand_side_menu()
        expect(self.page.locator(self.XP_COLLAPSE_MENU).first).to_be_visible()
        expect(self.page.locator(self.XP_SIDE_DEMAND_PURSUITS).first).to_be_visible()
        expect(self.page.locator(self.XP_SIDE_CREATE_PURSUIT).first).to_be_visible()

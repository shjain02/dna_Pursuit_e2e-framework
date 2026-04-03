
from __future__ import annotations

import config
from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    SSO_BUTTON = "//span[text()='Login using SSO']"
    USERNAME = "//input[@id='signInFormUsername']"
    PASSWORD = "//input[@id='signInFormPassword']"
    SIGN_IN = "//input[@value='Sign in']"
    COOKIE_CLOSE = "//button[@aria-label='Close']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def open_app(self) -> None:
        self.page.goto(config.BASE_URL, wait_until="domcontentloaded")

    def click_login_using_sso(self) -> None:
        self.click_first_visible(self.SSO_BUTTON)

    def enter_username(self, username: str | None = None) -> None:
        u = username or config.DNA_USERNAME
        self.fill_first_visible(self.USERNAME, u)

    def enter_password(self, password: str | None = None) -> None:
        p = password or config.DNA_PASSWORD
        self.fill_first_visible(self.PASSWORD, p)

    def click_sign_in(self) -> None:
        self.click_first_visible(self.SIGN_IN)

    def dismiss_cookie_banner_if_present(self) -> None:
        """Close cookie overlay if it appears (first visible Close button)."""
        try:
            btn = self.first_visible(self.COOKIE_CLOSE)
            btn.click(timeout=5_000)
        except Exception:
            pass

    def assert_demand_pursuits_heading(self) -> None:
        expect(self.page.get_by_text("Demand Pursuits", exact=True).first).to_be_visible(
            timeout=self.default_timeout_ms
        )

    def login_full_flow(self) -> None:
        self.open_app()
        self.click_login_using_sso()
        self.enter_username()
        self.enter_password()
        self.click_sign_in()
        self.page.wait_for_load_state("networkidle", timeout=60_000)
        self.dismiss_cookie_banner_if_present()
        self.assert_demand_pursuits_heading()

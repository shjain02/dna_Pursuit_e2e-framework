
from __future__ import annotations

from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class DemandPursuitPage(BasePage):
    XP_DEMAND_PURSUITS = "//button[@aria-label='Demand Pursuits']"
    XP_SEARCH_BTN = "//button[contains(@class,'search')]"
    XP_FIRST_ROW_NAME = "//tr[@data-row-key='0']/td/div"
    XP_TOOLTIP = '//div[@role="tooltip"]'
    XP_FIRST_DATA_ROW = "//tr[contains(@class, 'row-level-0')]"
    XP_COUNTRY_VALUE = "//span[text()='Country']/following-sibling::div[1]/div[1]"
    XP_SECTOR_VALUE = "//span[text()='Sector']/following-sibling::div[1]/div[1]"
    XP_PROPOSAL_TYPE_VALUE = "//span[text()='Proposal Type']/following-sibling::div[1]/div[1]"
    XP_UPDATE_STATUS_BTN = "//span[contains(., 'Update Status')]"
    XP_STATUS_IN_PROGRESS = "//div[@title='In Progress']"
    XP_H2_DESCRIPTION = "//h2[contains(., 'Description')]"
    XP_DESCRIPTION_EDIT_BTN = "//h2[contains(., 'Description')]/following-sibling::button[1]"
    XP_QL_EDITOR = "//div[contains(@class, 'ql-editor')]"
    XP_DESCRIPTION_MODAL_UPDATE = (
        "//div[contains(@class, 'ant-modal-footer')]//button[.//span[text()='Update']]"
    )

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def open_demand_pursuits(self) -> None:
        self.page.locator(f"xpath={self.XP_DEMAND_PURSUITS}").first.click()
        self.page.locator(f"xpath={self.XP_SEARCH_BTN}").first.wait_for(state="visible", timeout=self.default_timeout_ms)
        self.page.reload(wait_until="load")

    def search_pursuit_by_name(self, name: str) -> None:
        self.page.locator(f"xpath={self.XP_SEARCH_BTN}").first.click()
        self.page.wait_for_timeout(400)
        search_in = self.page.locator("input.ant-input").first
        search_in.fill(name)
        search_in.press("Enter")

    def expect_first_row_shows_name(self, name: str) -> None:
        cell = self.page.locator(f"xpath={self.XP_FIRST_ROW_NAME}").first
        cell.hover()
        tip = self.page.locator(f"xpath={self.XP_TOOLTIP}").first
        expect(tip).to_have_text(name, timeout=self.default_timeout_ms)

    def open_first_pursuit_row(self) -> None:
        self.page.locator(f"xpath={self.XP_FIRST_DATA_ROW}").first.click()

    def _detail_text(self, xpath: str) -> str:
        return self.page.locator(f"xpath={xpath}").first.inner_text().strip()

    def assert_detail_matches_created_pursuit(
        self, country: str, sector: str, proposal_type: str
    ) -> None:
        assert self._detail_text(self.XP_COUNTRY_VALUE) == country.strip()
        assert self._detail_text(self.XP_SECTOR_VALUE) == sector.strip()
        assert self._detail_text(self.XP_PROPOSAL_TYPE_VALUE) == proposal_type.strip()

    def update_status_to_in_progress(self) -> None:
        self.page.locator(f"xpath={self.XP_UPDATE_STATUS_BTN}").first.click()
        self.page.wait_for_timeout(500)
        self.page.locator(".ant-modal-wrap").last.locator(".ant-select-selector").first.click()
        self.page.wait_for_timeout(500)
        self.page.locator(f"xpath={self.XP_STATUS_IN_PROGRESS}").first.click()
        self.page.locator(".ant-modal-wrap").last.locator(f"xpath=.//span[text()='Update']").first.click()
        self.page.wait_for_timeout(1500)

    def edit_description_and_save(self, text: str) -> None:
        self.page.locator(f"xpath={self.XP_H2_DESCRIPTION}").first.scroll_into_view_if_needed()
        expect(self.page.locator(f"xpath={self.XP_H2_DESCRIPTION}").first).to_be_visible(
            timeout=self.default_timeout_ms
        )
        self.page.locator(f"xpath={self.XP_DESCRIPTION_EDIT_BTN}").first.click()
        editor = self.page.locator(f"xpath={self.XP_QL_EDITOR}").first
        editor.click()
        editor.fill(text)
        self.page.locator(f"xpath={self.XP_DESCRIPTION_MODAL_UPDATE}").last.click()
        self.page.wait_for_timeout(800)

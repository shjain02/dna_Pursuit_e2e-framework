
from __future__ import annotations

from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class CreatePursuitPage(BasePage):
    XP_CREATE_IN_SIDEBAR = "//button[@aria-label='Create Pursuit']"
    XP_CREATE_SUBMIT = "//button[./span[text()='Create']]"
    XP_CANCEL = "//button[@type='button']/span[text()='Cancel']"

    XP_ADD_NEW_CLIENT = "//span[text()='Add New Client']"
    XP_INPUT_NEW_CLIENT = "//input[@placeholder='Add New Client']"

    XP_INDUSTRY_DROPDOWN = (
        "//span[text()='Industry']/ancestor::div[contains(@class, 'ant-form-item-horizontal')][1]"
        "//div[contains(@class, 'ant-select-selector')]"
    )
    XP_INDUSTRY_OPTION_TMT = (
        "//div[@class='ant-select-item-option-content' and text()='Technology Media and Telecom']"
    )

    XP_SECTION_OPTION_TME = (
        "//div[contains(@class, 'ant-select-item-option-content') "
        "and contains(text(), 'Telecom, Media and Entertainment')]"
    )

    XP_SECTOR_DROPDOWN = (
        "//span[text()='Sector']/ancestor::div[contains(@class, 'ant-form-item-horizontal')][1]"
        "//div[contains(@class, 'ant-select-selector')]"
    )

    XP_SAVE_CLIENT = "//button[.//span[text()='Save']]"

    XP_PURSUIT_NAME = "//input[@placeholder='Enter pursuit name']"
    XP_PROPOSAL_RFI = "//div[@title='RFI']"
    XP_PROJECT_TYPE_INTEGRATION = "//div[@title='Integration Services']"
    XP_COUNTRY_ALGERIA = "//div[@title='Algeria']"
    XP_BILLING_TM = "//div[@title='Fixed Fee']"

    XP_DATE_RANGE_TRIGGER = (
        "//div[@class='ant-form-item-control-input-content']"
        "/div[contains(@class, 'dna-datepicker-popup')]"
    )
    XP_DONE = "//span[text()='Done']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def open_from_sidebar(self) -> None:
        self.page.locator(self.XP_CREATE_IN_SIDEBAR).first.click()

    def click_create_without_filling(self) -> None:
        self.click_first_visible(self.XP_CREATE_SUBMIT)

    def _mandatory_error_xpaths(self) -> list[str]:
        """Locators for the 9 validation messages after empty submit."""
        return [
            "//div[@class='sc-iHbSHG htDvlB' and contains(text(), 'Client')]",
            "//span[contains(text(), 'Pursuit name is required')]",
            "//div[text()='Proposal type is required']",
            "//div[contains(text(), 'Project type is required')]",
            "//div[text()='Country is required']",
            "//div[contains(text(), 'Industry is required')]",
            "//div[text()='Sector is required']",
            "//div[contains(text(), 'Billing arrangement is required')]",
            "//div[contains(text(), 'Date range')]",
        ]

    def assert_nine_mandatory_errors(self) -> None:
        for xpath in self._mandatory_error_xpaths():
            loc = self.first_visible(xpath)
            expect(loc).to_be_visible(timeout=self.default_timeout_ms)

    def assert_cancel_and_create_visible_only(self) -> None:
        expect(self.first_visible(self.XP_CANCEL)).to_be_visible(timeout=self.default_timeout_ms)
        expect(self.first_visible(self.XP_CREATE_SUBMIT)).to_be_visible(timeout=self.default_timeout_ms)

    def start_add_new_client(self) -> None:
        self.page.locator(self.XP_ADD_NEW_CLIENT).first.click()

    def fill_new_client_name(self, name: str = "Shruti") -> None:
        self.page.locator(self.XP_INPUT_NEW_CLIENT).first.fill(name)

    def select_industry_technology_media_telecom(self) -> None:
        self.page.locator(f"xpath={self.XP_INDUSTRY_DROPDOWN}").first.click()
        self.page.locator(f"xpath={self.XP_INDUSTRY_OPTION_TMT}").first.click()

    def select_sector_telecom_media_entertainment(self) -> None:
        self.page.locator(f"xpath={self.XP_SECTOR_DROPDOWN}").first.click()
        self.page.locator(f"xpath={self.XP_SECTION_OPTION_TME}").first.click()

    def save_client_panel(self) -> None:
        self.page.locator(f"xpath={self.XP_SAVE_CLIENT}").first.click()
        expect(self.page.locator(self.XP_INPUT_NEW_CLIENT)).not_to_be_visible(
            timeout=self.default_timeout_ms
        )

    def fill_pursuit_name(self, name: str = "Shruti") -> None:
        self.page.locator(self.XP_PURSUIT_NAME).first.fill(name)

    def _open_ant_select_by_placeholder(self, placeholder_text: str) -> None:
        root = self.page.locator("div.ant-select").filter(
            has=self.page.locator(
                "span.ant-select-selection-placeholder", has_text=placeholder_text
            )
        ).first
        root.locator(".ant-select-selector").click()

    def select_proposal_rfi(self) -> None:
        self._open_ant_select_by_placeholder("Select proposal type")
        self.page.locator(self.XP_PROPOSAL_RFI).first.click()

    def select_project_type_integration_services(self) -> None:
        self._open_ant_select_by_placeholder("Select project type")
        self.page.locator(self.XP_PROJECT_TYPE_INTEGRATION).first.click()

    def select_country_algeria(self) -> None:
        self._open_ant_select_by_placeholder("Select country")
        self.page.wait_for_timeout(500)
        self.page.locator(self.XP_COUNTRY_ALGERIA).first.click()

    def select_billing_tm(self) -> None:
        self._open_ant_select_by_placeholder("Select billing arrangement")
        self.page.locator(self.XP_BILLING_TM).first.click()

    def pick_project_duration_sample_range(self) -> None:
        self.page.locator(self.XP_DATE_RANGE_TRIGGER).first.click()
        self.page.wait_for_timeout(800)
        dropdown = self.page.locator(".ant-picker-dropdown").locator("visible=true").first
        table = dropdown.locator("table").first
        row = table.locator("tbody tr").nth(1)
        row.locator("td").nth(3).click()
        row.locator("td").nth(4).click()
        self.page.locator(f"xpath={self.XP_DONE}").first.click()

    def submit_create(self) -> None:
        self.click_first_visible(self.XP_CREATE_SUBMIT)

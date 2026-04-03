
from __future__ import annotations

from config import (
    EXPECTED_PURSUIT_COUNTRY,
    EXPECTED_PURSUIT_PROPOSAL_TYPE,
    EXPECTED_PURSUIT_SECTOR,
    unique_name,
)
from pages.create_pursuit_page import CreatePursuitPage
from pages.dashboard_page import DashboardPage
from pages.demand_pursuit_page import DemandPursuitPage


def test_demand_pursuit_search_validate_and_update(
    logged_in_page,
    dashboard_page: DashboardPage,
    create_pursuit_page: CreatePursuitPage,
    demand_pursuit_page: DemandPursuitPage,
) -> None:
    name = unique_name()
    dashboard_page.expand_side_menu()
    create_pursuit_page.open_from_sidebar()
    create_pursuit_page.click_create_without_filling()
    create_pursuit_page.assert_nine_mandatory_errors()
    create_pursuit_page.assert_cancel_and_create_visible_only()
    create_pursuit_page.start_add_new_client()
    create_pursuit_page.fill_new_client_name(name)
    create_pursuit_page.select_industry_technology_media_telecom()
    create_pursuit_page.select_sector_telecom_media_entertainment()
    create_pursuit_page.save_client_panel()

    create_pursuit_page.fill_pursuit_name(name)
    create_pursuit_page.select_proposal_rfi()
    create_pursuit_page.select_project_type_integration_services()
    create_pursuit_page.select_country_algeria()
    create_pursuit_page.select_billing_tm()
    create_pursuit_page.pick_project_duration_sample_range()
    create_pursuit_page.submit_create()

    logged_in_page.wait_for_timeout(2000)
    dashboard_page.expand_side_menu()
    demand_pursuit_page.open_demand_pursuits()
    demand_pursuit_page.search_pursuit_by_name(name)
    demand_pursuit_page.expect_first_row_shows_name(name)
    demand_pursuit_page.open_first_pursuit_row()
    demand_pursuit_page.assert_detail_matches_created_pursuit(
        EXPECTED_PURSUIT_COUNTRY,
        EXPECTED_PURSUIT_SECTOR,
        EXPECTED_PURSUIT_PROPOSAL_TYPE,
    )
    demand_pursuit_page.update_status_to_in_progress()
    demand_pursuit_page.edit_description_and_save("Test")

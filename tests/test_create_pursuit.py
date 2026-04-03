
from __future__ import annotations

from config import unique_name
from pages.create_pursuit_page import CreatePursuitPage
from pages.dashboard_page import DashboardPage


def test_create_pursuit_validation_and_happy_path(logged_in_page, dashboard_page: DashboardPage, create_pursuit_page: CreatePursuitPage) -> None:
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

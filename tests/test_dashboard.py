"""Dashboard checks on Demand Pursuits landing page."""
from __future__ import annotations

from pages.dashboard_page import DashboardPage


def test_dashboard_categories_counts_apps_notifications_sidebar(logged_in_page, dashboard_page: DashboardPage) -> None:
    dashboard_page.assert_six_categories_visible()
    dashboard_page.read_and_print_category_counts()
    dashboard_page.assert_apps_and_notifications_visible()
    dashboard_page.click_apps()
    dashboard_page.click_notifications()
    dashboard_page.assert_side_menu_three_options()

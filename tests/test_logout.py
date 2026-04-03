
from __future__ import annotations

from pages.logout_page import LogoutPage


def test_logout_via_profile_menu(logged_in_page, logout_page: LogoutPage) -> None:
    logout_page.logout_via_profile_menu()

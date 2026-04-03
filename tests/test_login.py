
from __future__ import annotations

from pages.login_page import LoginPage


def test_login_and_see_demand_pursuits(login_page: LoginPage) -> None:
    login_page.login_full_flow()

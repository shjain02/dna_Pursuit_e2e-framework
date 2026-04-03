
from __future__ import annotations

import pytest
from playwright.sync_api import Page

from pages.create_pursuit_page import CreatePursuitPage
from pages.dashboard_page import DashboardPage
from pages.demand_pursuit_page import DemandPursuitPage
from pages.login_page import LoginPage
from pages.logout_page import LogoutPage


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def dashboard_page(page: Page) -> DashboardPage:
    return DashboardPage(page)


@pytest.fixture
def create_pursuit_page(page: Page) -> CreatePursuitPage:
    return CreatePursuitPage(page)


@pytest.fixture
def demand_pursuit_page(page: Page) -> DemandPursuitPage:
    return DemandPursuitPage(page)


@pytest.fixture
def logout_page(page: Page) -> LogoutPage:
    return LogoutPage(page)


@pytest.fixture
def logged_in_page(page: Page, login_page: LoginPage) -> Page:
    login_page.login_full_flow()
    return page

# conftest.py - the SHARED fixtures file for the WHOLE day15 project
# pytest reads this file automatically. Do NOT import it. Do NOT rename it.
# Bonus job: because it sits in day15/, pytest lets tests in day15/tests/
# find the pages/ folder ("from pages.login_page import LoginPage").
# Sitting 2: our fixtures (logged_in_page, ...) will go here.
import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage

@pytest.fixture
def logged_in_page(page : Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    yield page

# Day 15 - Sitting 2, Part 7: all LOGIN tests for the mini project
# Test 1: valid login (smoke)  |  Test 2: invalid logins from CSV (regression)
# Run from D:\Automation_Testing:  py -m pytest day15/tests/test_login.py -v
# Type the code from the chat BELOW this comment.
import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from read_test_data import read_invalid_login_data
from pages.inventory_page import InventoryPage

@pytest.mark.smoke
def test_valid_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

@pytest.mark.regression
@pytest.mark.parametrize("username, password, expected_error", read_invalid_login_data())
def test_invalid_login(page: Page, username, password, expected_error):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(username, password)
    expect(login_page.error_message).to_have_text(expected_error)

# SMOKE test: a logged-in user can log out
@pytest.mark.smoke
def test_logout(logged_in_page: Page):
    inventory_page = InventoryPage(logged_in_page)
    # Open the menu and click Logout
    inventory_page.logout()
    # Expected result: we are back on the login page
    expect(logged_in_page).to_have_url("https://www.saucedemo.com/")

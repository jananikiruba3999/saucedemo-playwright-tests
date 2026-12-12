# Day 15 - CHECKOUT tests for the mini project
# Test 1: complete order (smoke)  |  Test 2: empty first name -> error (regression)
# Run from D:\Automation_Testing:  py -m pytest day15/tests/test_checkout.py -v --headed
import pytest
from playwright.sync_api import Page, expect
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


# SMOKE test: a user can buy an item from start to end
@pytest.mark.smoke
def test_checkout_complete(logged_in_page: Page):
    inventory_page = InventoryPage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    checkout_page = CheckoutPage(logged_in_page)
    inventory_page.add_backpack()
    inventory_page.open_cart()
    cart_page.checkout()
    checkout_page.fill_information("Asha", "Rao", "560001")
    checkout_page.finish()
    # Expected result: the thank-you message
    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")


# REGRESSION test: an empty first name shows an error
@pytest.mark.regression
def test_checkout_empty_first_name(logged_in_page: Page):
    inventory_page = InventoryPage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    checkout_page = CheckoutPage(logged_in_page)
    inventory_page.add_backpack()
    inventory_page.open_cart()
    cart_page.checkout()
    # Leave the first name empty: "" = empty text
    checkout_page.fill_information("", "Rao", "560001")
    # Expected result: the red error box asks for the first name
    expect(checkout_page.error_message).to_have_text("Error: First Name is required")

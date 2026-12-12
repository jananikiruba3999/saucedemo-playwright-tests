# Day 15 - Sitting 2, Part 8: CART tests for the mini project
# Uses the logged_in_page fixture from day15/conftest.py (no login steps here!)
# Run from D:\Automation_Testing:  py -m pytest day15/tests/test_cart.py -v
# Type the code from the chat BELOW this comment.
import pytest
from playwright.sync_api import expect
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

@pytest.mark.regression
def test_add_to_cart_badge(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_backpack()
    expect(inventory_page.cart_badge).to_have_text("1")

# The item we added is really inside the cart

@pytest.mark.regression
def test_item_in_cart(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    inventory_page.add_backpack()
    inventory_page.open_cart()
    # Wait until the cart page is really open
    expect(cart_page.title).to_have_text("Your Cart")
    # Expected result: the cart shows the Backpack
    expect(cart_page.item_name).to_have_text("Sauce Labs Backpack")

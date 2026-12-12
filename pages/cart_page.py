# Day 13 - Practice Task 2: the CART page object
# This file has NO tests. Write the CartPage class BELOW this comment.
# Names:  file = cart_page.py   class = CartPage   object (in the test) = cart_page
from playwright.sync_api import Page

# The blueprint for the Cart page ("Your Cart")
class CartPage:

    def __init__(self, page: Page):
        # Remember the browser tab
        self.page = page
        # LOCATORS on the CART page: heading, item name, Checkout button
        self.title = page.locator(".title")
        self.item_name = page.locator(".inventory_item_name")
        self.checkout_button = page.locator("[data-test='checkout']")

    # ACTION: click the Checkout button
    def checkout(self):
        self.checkout_button.click()

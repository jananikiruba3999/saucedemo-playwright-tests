# Day 13 - Part 3c: the PRODUCTS page object (saucedemo calls this page "inventory")
# This file has NO tests. It only keeps the products page's locators + actions.
# Type the InventoryPage code from the chat BELOW this comment.

from playwright.sync_api import Page

# The blueprint for the Products page
class InventoryPage:

    def __init__(self, page: Page):
        # Remember the browser tab
        self.page = page
        # LOCATORS: the page heading, Backpack button, red cart badge, cart icon
        self.title = page.locator(".title")
        self.backpack_add_button = page.locator("[data-test='add-to-cart-sauce-labs-backpack']")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_icon = page.locator(".shopping_cart_link")
        self.menu_button = page.locator("#react-burger-menu-btn")
        self.logout_link = page.locator("[data-test = 'logout-sidebar-link']")
    # ACTION 1: add the Backpack to the cart
    def add_backpack(self):
        self.backpack_add_button.click()

    # ACTION 2: open the cart page
    def open_cart(self):
        self.cart_icon.click()
    def logout(self,):
        self.menu_button.click()
        self.logout_link.click()
        
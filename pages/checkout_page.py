# Day 15 - Sitting 1: the CHECKOUT page object (NEW page!)
# Saucedemo checkout has 3 screens:
#   Step One   = "Checkout: Your Information"  (first name, last name, postal code, Continue)
#   Step Two   = "Checkout: Overview"          (items + total, Finish)
#   Complete   = "Checkout: Complete!"         ("Thank you for your order!")
# This file has NO tests. Type the CheckoutPage class from the chat BELOW this comment.
# Names:  file = checkout_page.py   class = CheckoutPage   object (in the test) = checkout_page
from playwright.sync_api import Page

class CheckoutPage:

    def __init__(self, page : Page):
        self.page = page
        self.first_name_box = page.locator("[data-test = 'firstName']")
        self.last_name_box = page.locator("[data-test = 'lastName']")
        self.postal_code_box = page.locator("[data-test = 'postalCode']")
        self.continue_button = page.locator("[data-test = 'continue']")
        self.error_message = page.locator("[data-test = 'error']")
        self.finish_button = page.locator("[data-test = 'finish']")
        self.complete_header = page.locator(".complete-header")

    def fill_information(self, first_name, last_name, postal_code):
        self.first_name_box.fill(first_name)
        self.last_name_box.fill(last_name)
        self.postal_code_box.fill(postal_code)
        self.continue_button.click()
        
    def finish(self):
        self.finish_button.click()



# Day 13 - Part 3b: the LOGIN PAGE object (the "blueprint" for saucedemo's login page)
# This file has NO tests. It only keeps the login page's locators + actions.
# Type the LoginPage code from the chat BELOW this commen
from playwright.sync_api import Page
class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_box = page.get_by_placeholder("Username")
        self.password_box = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name = "Login")
        self.error_message= page.locator("[data-test = 'error']")
    def open(self):
        self.page.goto("https://www.saucedemo.com")
    def login(self, username, password):
        self.username_box.fill(username)
        self.password_box.fill(password)
        self.login_button.click()
        


import re
from playwright.sync_api import Page


class LicenseLookupPage:

    URL = "https://fsbptpll.powerappsportals.com/License-Search/"

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.first_name = page.get_by_role(
            "textbox", name="First Name"
        )

        self.last_name = page.get_by_role(
            "textbox", name="Last Name"
        )

        self.jurisdiction_dropdown = page.get_by_role(
            "combobox"
        )

        self.search_button = page.get_by_role(
            "button", name="Search", exact=True
        )

        self.continue_button = page.get_by_role(
            "button", name="Continue", exact=True
        )

        self.authorization_buttons = page.get_by_role(
            "button",
            name=re.compile(r"Show the \d+ authorizations? held by")
        )

    # Page actions
    def navigate(self):
        self.page.goto(self.URL)

    def enter_first_name(self, first_name):
        self.first_name.fill(first_name)

    def enter_last_name(self, last_name):
        self.last_name.fill(last_name)

    def select_jurisdiction(self, jurisdiction):
        self.jurisdiction_dropdown.select_option(label=jurisdiction)

    def click_search(self):
        self.search_button.click()

    def confirm_search(self):
        self.continue_button.click()

    def expand_first_authorization(self):
        self.authorization_buttons.first.click()


import re
from playwright.sync_api import Page


class InterestCalculatorPage:
    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.principal_input = "input[name='cstartingprinciple']"
        self.interest_input = "input[name='cinterestrate']"
        self.years_input = "input[name='cyears']"
        self.compound_select = "select[name='ccompound']"
        self.calculate_button = page.get_by_role(
            "button", name="Calculate", exact=True
        )

        # Locate the ending balance in the results table
        self.result_text = page.get_by_role("row").filter(
            has_text=re.compile(r"^\s*Ending balance\s*\$")
        ).locator("td").last

    def reset_optional_inputs(self):
        self.page.fill("input[name='cannualaddition']", "0")
        self.page.fill("input[name='cmonthlyaddition']", "0")
        self.page.fill("input[name='cmonths']", "0")
        self.page.fill("input[name='ctaxtrate']", "0")
        self.page.fill("input[name='cinflationrate']", "0")
        print("Reset optional inputs to zero")

    def fill_principal(self, value):
        self.page.fill(self.principal_input, str(value))
        print(f"Filled Principal with: {value}")

    def fill_interest(self, value):
        self.page.fill(self.interest_input, str(value))
        print(f"Filled Interest Rate with: {value}")

    def fill_years(self, value):
        self.page.fill(self.years_input, str(value))
        print(f"Filled Years with: {value}")

    def select_compound(self, value):
        self.page.select_option(self.compound_select, value=value)
        print(f"Selected Compound Frequency: {value}")

    def click_calculate(self):
        self.calculate_button.click()
        print("Clicked Calculate button")

    def get_result(self):
        self.result_text.wait_for(state="visible", timeout=10000)
        result = self.result_text.inner_text()
        print(f"Calculation result found: {result}")
        return result

    def take_screenshot(self, filename):
        self.page.screenshot(path=filename)
        print(f"Screenshot saved to: {filename}")

import csv
import pytest
from pytest_bdd import scenarios
from pages.interest_calculator_page import InterestCalculatorPage
from steps import interest_calculator_steps

# Link the BDD feature file
scenarios('../features/interest_calculator.feature')

# CSV-driven test
def load_test_data():
    with open('data/testdata.csv', newline='') as f:
        reader = csv.DictReader(f)
        return [row for row in reader]

@pytest.mark.parametrize("data", load_test_data())
def test_interest_calculator(data):
    principal = data['principal']
    rate = data['rate']
    years = data['years']
    compound = data['compound']
    expected_result = data.get('expected_result', '').strip()

    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.calculator.net/interest-calculator.html")
        calc_page = InterestCalculatorPage(page)

        calc_page.fill_principal(principal)
        calc_page.fill_interest(rate)
        calc_page.fill_years(years)
        calc_page.select_compound(compound)
        calc_page.click_calculate()

        result = calc_page.get_result()
        calc_page.take_screenshot(f"reports/{principal}_{compound}.png")

        # Validation logic
        if expected_result.lower() == "error":
            assert "error" in result.lower() or result == "", f"Expected an error but got {result}"
        else:
            # Compare numeric part only to handle formatting
            assert expected_result.replace(",", "")[:6] in result.replace(",", ""), f"Expected {expected_result}, got {result}"

        print(f"\n✅ Test Completed for {principal}, {rate}%, {years} years ({compound}) → Result: {result}")
        browser.close()

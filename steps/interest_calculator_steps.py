import pytest
from pytest_bdd import given, when, then, parsers
from playwright.sync_api import sync_playwright
from pages.interest_calculator_page import InterestCalculatorPage

# Shared fixture for Playwright
@pytest.fixture
def context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        calc_page = InterestCalculatorPage(page)
        yield {"p": p, "browser": browser, "page": page, "calc_page": calc_page}
        browser.close()

@given("I open the Interest Calculator page")
def open_interest_calculator(context):
    context["page"].goto("https://www.calculator.net/interest-calculator.html")

@when(parsers.parse('I enter principal "{principal}"'))
def enter_principal(context, principal):
    context["calc_page"].fill_principal(principal)

@when(parsers.parse('I enter interest rate "{rate}"'))
def enter_interest(context, rate):
    context["calc_page"].fill_interest(rate)

@when(parsers.parse('I enter years "{years}"'))
def enter_years(context, years):
    context["calc_page"].fill_years(years)

@when(parsers.parse('I select "{compound}" as compound frequency'))
def select_compound(context, compound):
    context["calc_page"].select_compound(compound)

@when("I click Calculate")
def click_calculate(context):
    context["calc_page"].click_calculate()

@then(parsers.parse("I should see the future value calculated"))
def check_result(context):
    result = context["calc_page"].get_result()
    context["calc_page"].take_screenshot("reports/bdd_result.png")
    print(f"✅ BDD Test Result: {result}")

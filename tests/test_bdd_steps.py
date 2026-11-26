
import pytest
from pytest_bdd import given, when, then, parsers, scenarios
from playwright.sync_api import sync_playwright
from pages.interest_calculator_page import InterestCalculatorPage

scenarios("../features/interest_calculator.feature")


# Shared fixture for Playwright browser and page
@pytest.fixture
def context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        yield page
        browser.close()


@given("I open the Interest Calculator page")
def open_interest_calculator_page(context):
    context.goto("https://www.calculator.net/interest-calculator.html")
    context.calc_page = InterestCalculatorPage(context)
    context.calc_page.reset_optional_inputs()


@when(parsers.parse("I enter {principal} as principal"))
def enter_principal(context, principal):
    context.calc_page.fill_principal(principal)


@when(parsers.parse("I enter {rate} as interest rate"))
def enter_interest(context, rate):
    context.calc_page.fill_interest(rate)


@when(parsers.parse("I enter {years} as years"))
def enter_years(context, years):
    context.calc_page.fill_years(years)


@when(parsers.parse("I select {compound} as compound frequency"))
def select_compound(context, compound):
    context.calc_page.select_compound(compound)


@when("I click Calculate")
def click_calculate(context):
    context.calc_page.click_calculate()


@then(parsers.parse("I should see the result {expected_result}"))
def verify_result(context, expected_result):
    result = context.calc_page.get_result()
    context.calc_page.take_screenshot(f"reports/{expected_result}.png")

    actual = result.replace(",", "").replace("$", "").strip()
    expected = expected_result.replace(",", "").replace("$", "").strip()

    assert actual == expected, f"Expected {expected}, got {actual}"

    print(f"\nVerified result: Expected {expected}, Got {actual}")


import pytest
from pytest_bdd import given, when, then, parsers
from playwright.sync_api import sync_playwright, expect
from pages.license_lookup_page import LicenseLookupPage
from pathlib import Path


@pytest.fixture
def license_page():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        yield LicenseLookupPage(page)

        context.close()
        browser.close()


@given("I navigate to the Public License Lookup application")
def navigate_to_application(license_page):
    license_page.navigate()


@when(parsers.parse('I enter "{first_name}" as the first name'))
def enter_first_name(license_page, first_name):
    license_page.enter_first_name(first_name)


@when(parsers.parse('I enter "{last_name}" as the last name'))
def enter_last_name(license_page, last_name):
    license_page.enter_last_name(last_name)


@when(parsers.parse('I select "{jurisdiction}" as the jurisdiction'))
def select_jurisdiction(license_page, jurisdiction):
    license_page.select_jurisdiction(jurisdiction)


@when("I click the Search button")
def click_search(license_page):
    license_page.click_search()


@when("I confirm the search")
def confirm_search(license_page):
    license_page.confirm_search()


@then("search results should be displayed")
def verify_search_results(license_page):
    expect(
        license_page.authorization_buttons.first
    ).to_be_visible(timeout=15000)


@when("I expand the first available authorisation")
def expand_authorization(license_page):
    license_page.expand_first_authorization()


@then("the authorisation details should be visible")
def verify_authorization_details(license_page):
    expect(
        license_page.authorization_buttons.first
    ).to_have_attribute("aria-expanded", "true")

    Path("reports").mkdir(exist_ok=True)

    license_page.page.screenshot(
        path="reports/license_lookup_passed.png",
        full_page=True
    )

    print("Power Pages test passed successfully")
    print("Screenshot saved to reports/license_lookup_passed.png")

from playwright.sync_api import sync_playwright
from pages.interest_calculator_page import InterestCalculatorPage

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.calculator.net/interest-calculator.html")

    calc_page = InterestCalculatorPage(page)
    calc_page.fill_principal("10000")
    calc_page.fill_interest("5")
    calc_page.fill_years("3")
    calc_page.select_compound("semiannually")
    calc_page.click_calculate()
    print("Result:", calc_page.get_result())
    browser.close()

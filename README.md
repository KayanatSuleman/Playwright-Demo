# Playwright Demo — Python Test Automation Framework

<img width="194" height="122" alt="Playwright-demo" src="https://github.com/user-attachments/assets/7cd28903-f31f-4a79-b1c7-69a00d3a1a99" />

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-1.55.0-2EAD33)
![Pytest](https://img.shields.io/badge/Pytest-9.0.0-0A9EDC?logo=pytest&logoColor=white)
![Pytest-BDD](https://img.shields.io/badge/Pytest--BDD-8.1.0-6B7280)

## Overview

I developed this browser automation project to demonstrate how Python and Playwright can be used to validate financial calculations through behaviour-driven and data-driven testing. The project tests the public [Calculator.net Interest Calculator](https://www.calculator.net/interest-calculator.html).

The framework uses the Page Object Model (POM) to separate browser interactions from test logic, Pytest for execution and assertions, and Gherkin to express an expected business outcome in a readable format. It also captures screenshots and prints execution details to support test investigation.

This is a personal portfolio project under active development, rather than a production-ready regression suite.

## Technology stack

| Technology | Version | Purpose |
| --- | --- | --- |
| Python | 3.14.0 (previous local run) | Programming language |
| Playwright | 1.55.0 | Synchronous browser automation with Chromium |
| Pytest | 9.0.0 | Fixtures, parameterisation and assertions |
| Pytest-BDD | 8.1.0 | Gherkin scenario binding and step definitions |
| Gherkin (`gherkin-official`) | 29.0.0 | Given/When/Then scenario syntax |
| CSV (`csv.DictReader`) | Python standard library | External test data |
| Git / GitHub | — | Version control and source management |

All third-party Python dependencies are pinned in `requirements.txt`.

## Repository structure

```text
Playwright-Demo/
├── data/
│   └── testdata.csv
├── features/
│   └── interest_calculator.feature
├── pages/
│   ├── __init__.py
│   └── interest_calculator_page.py
├── steps/
│   └── interest_calculator_steps.py
├── tests/
│   ├── __init__.py
│   ├── test_bdd_steps.py
│   └── test_interest_calculator_bdd.py
├── reports/                      # Screenshot evidence
├── test_locators.py              # Standalone locator smoke script
├── requirements.txt
├── .gitignore
└── README.md
```

Generated Python bytecode directories are omitted from this diagram. They are present in the reviewed snapshot and should be excluded from future commits.

## Framework architecture

```mermaid
flowchart TD
    A[Gherkin feature file] --> B[BDD test and step definitions]
    C[CSV test data] --> D[Pytest parameterised test]
    B --> E[InterestCalculatorPage]
    D --> E
    F[Standalone locator script] --> E
    E --> G[Playwright synchronous API]
    G --> H[Chromium browser]
    H --> I[Calculator.net Interest Calculator]
    I --> E
    E --> J[Ending balance retrieval]
    J --> K[BDD exact result assertion]
    J --> L[CSV validation - needs improvement]
    E --> M[Screenshot evidence]
```

### Page Object Model

`InterestCalculatorPage` centralises the selectors and browser actions used by the tests. It provides methods for entering the principal, interest rate and duration; choosing a compounding frequency; calculating and retrieving the ending balance; resetting optional inputs; and capturing screenshots.

The implementation combines CSS attribute selectors for form controls, a role-based selector for the Calculate button, and a regular-expression-filtered table row for the ending balance. Result retrieval waits for the result cell to become visible, with a timeout of 10 seconds.

### Behaviour-driven testing

`features/interest_calculator.feature` defines the expected behaviour. `tests/test_bdd_steps.py` links that scenario to Pytest-BDD step definitions and uses a fixture to launch and close a Chromium browser for the scenario. A separate step module exists under `steps/`, but its wording does not currently match the active feature file and needs consolidation.

### Data-driven testing

`tests/test_interest_calculator_bdd.py` loads records from `data/testdata.csv` using `csv.DictReader` and executes one parameterised browser test for each row. The three records exercise annual, monthly and semiannual compounding. The input combinations are implemented; reliable expected-result validation is not yet complete.

## Test coverage

### Verified BDD scenario: annual compound interest

```gherkin
Feature: Interest Calculator

  Scenario: Calculate annual compound interest
    Given I open the Interest Calculator page
    When I enter 1000 as principal
    And I enter 5 as interest rate
    And I enter 2 as years
    And I select annually as compound frequency
    And I click Calculate
    Then I should see the result 1102.50
```

The BDD scenario resets annual and monthly contributions, extra months, tax and inflation to zero before entering the test inputs. This isolates the compound interest calculation from optional calculator settings.

For this scenario, the expected ending balance is calculated as `1000 × (1 + 0.05)^2 = 1102.50`.

| Input / outcome | Value |
| --- | --- |
| Initial investment | $1,000 |
| Annual interest rate | 5% |
| Investment duration | 2 years |
| Compounding | Annually |
| Expected ending balance | $1,102.50 |
| Observed ending balance | $1,102.50 |
| Previous local execution | Passed |

The assertion removes currency symbols, commas and surrounding whitespace, then compares the resulting actual and expected strings for exact equality.

### CSV-driven coverage (in development)

| Principal | Annual rate | Years | Compounding | Captured ending balance |
| ---: | ---: | ---: | --- | ---: |
| $10,000 | 5% | 3 | Annually | $28,126.88 |
| $5,000 | 3% | 5 | Monthly | $33,183.93 |
| $12,000 | 4% | 2 | Semiannually | $23,603.35 |

These balances are observations from the existing screenshots, not verified expected outcomes. The screenshots show a $5,000 annual contribution and 3% inflation setting. The CSV test does not reset these optional fields, and the CSV currently has no `expected_result` column. As a result, the current substring assertion can pass without checking an expected value. This is a known limitation, not evidence of passing financial validation.

## Installation and execution

The previous successful run used Python 3.14.0 on macOS. The following setup commands are intended for macOS/Linux; a clean installation has not yet been independently validated. The application under test is external, so execution requires an internet connection and a working graphical browser session (the current tests run with `headless=False`).

```bash
git clone https://github.com/KayanatSuleman/Playwright-Demo.git
cd Playwright-Demo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
mkdir -p reports
```

### Run the verified BDD scenario

```bash
python -m pytest tests/test_bdd_steps.py -v -s
```

Example output from the previous local execution:

```text
Reset optional inputs to zero
Filled Principal with: 1000
Filled Interest Rate with: 5
Filled Years with: 2
Selected Compound Frequency: annually
Clicked Calculate button
Calculation result found: $1,102.50
Screenshot saved to: reports/1102.50.png
Verified result: Expected 1102.50, Got 1102.50
```

### Run the parameterised CSV test only

```bash
python -m pytest tests/test_interest_calculator_bdd.py::test_interest_calculator -v -s
```

This is useful for developing the data-driven execution path. Do not treat its current passing assertions as proof of numerical correctness until expected values and input defaults are fixed.

### Run the standalone locator script

```bash
python test_locators.py
```

The script launches Chromium, enters a principal of 10,000, a rate of 5%, a duration of three years and semiannual compounding, then prints the ending balance. It is a locator exploration script, not an assertion-based test.

A full unfiltered Pytest run is not currently recommended: the standalone script executes browser actions during import, and the CSV test module also registers the feature scenario without matching locally discoverable steps.

## Test evidence

The page object captures screenshots at the end of browser interactions. Four example screenshots are included in the reviewed repository:

- [Annual BDD scenario — $1,102.50](reports/1102.50.png)
- [CSV — annual compounding](reports/10000_annually.png)
- [CSV — monthly compounding](reports/5000_monthly.png)
- [CSV — semiannual compounding](reports/12000_semiannually.png)

The BDD screenshot contains a consent overlay, although the result is visible behind it. Handling this overlay is a planned reliability improvement. Screenshots are captured before assertions and therefore provide execution evidence rather than independently proving test success.

## Current limitations and development roadmap

The following improvements are identified from the current implementation:

- [x] Implement reusable page object and browser actions.
- [x] Execute a Gherkin-based scenario with an exact expected-result assertion.
- [x] Implement CSV-based Pytest parameterisation.
- [x] Capture screenshots and console execution logs.
- [ ] Add independently calculated expected balances to the CSV and replace the substring assertion with a strict numeric comparison.
- [ ] Reset optional fields consistently across all test paths.
- [ ] Consolidate duplicate BDD step definitions and remove unintended duplicate scenario registration.
- [ ] Move standalone locator execution behind a `__main__` guard or outside Pytest discovery.
- [ ] Handle consent overlays and make browser execution configurable for headless runs.
- [ ] Configure `.gitignore` and remove tracked Python caches; distinguish generated reports from curated evidence.
- [ ] Add negative, boundary and cross-browser test coverage.
- [ ] Add automated reporting and a GitHub Actions CI workflow.

No continuous integration workflow, HTML report generation, or cross-browser execution is implemented in the reviewed snapshot.

## Author

**Kayanat Suleman** — Software Development Engineer in Test (SDET)

[GitHub profile](https://github.com/KayanatSuleman)

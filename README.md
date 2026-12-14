
# Playwright Demo — Multi-Application Python Test Automation Framework

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-1.55.0-2EAD33)
![Pytest](https://img.shields.io/badge/Pytest-9.0.0-0A9EDC?logo=pytest&logoColor=white)
![Pytest-BDD](https://img.shields.io/badge/Pytest--BDD-8.1.0-6B7280)

## Overview

I developed this browser automation framework to demonstrate how Python and Playwright can support multiple web applications using a consistent, maintainable test automation architecture.

Initially focused on financial calculations, I extended the framework to automate a genuine Microsoft Power Pages application without introducing a separate testing framework.

The framework incorporates:

- Behaviour-Driven Development (BDD)
- Page Object Model (POM)
- Data-driven testing
- Reusable browser interactions
- Dynamic element locators
- Automated assertions
- Screenshot evidence capture
- Multi-application test execution

This is a personal portfolio project under active development, rather than a production-ready regression suite.

## Automated Test Demonstrations

### Microsoft Power Pages 

https://github.com/user-attachments/assets/20820329-b271-4ea7-934b-16c6d1a641f3

### Compound Interest Calculator

https://github.com/user-attachments/assets/134f6b3f-ad3d-4202-b433-2aa28f612670

### Microsoft Power Pages — Public License Lookup

<!-- Insert Power Pages demonstration GIF or video here -->

The automated journey demonstrates browser navigation, form interactions, jurisdiction selection, search result validation and authorisation expansion within a Microsoft Power Pages application.

## Applications Under Test

| Application | Test coverage |
| --- | --- |
| [Calculator.net Interest Calculator](https://www.calculator.net/interest-calculator.html) | Financial calculations, form interactions and exact result validation |
| [FSBPT Public License Lookup](https://fsbptpll.powerappsportals.com/License-Search/) | Microsoft Power Pages automation, dropdown selection, search results and authorisation expansion |

## Latest Test Execution Results

Successfully executed both BDD scenarios on 14 December 2026.

| Metric | Result |
| --- | --- |
| BDD tests executed | 2 |
| Tests passed | 2 |
| Tests failed | 0 |
| Pass rate | 100% |
| Total execution time | 17.52 seconds |
| Browser | Chromium |
| Operating system | macOS |
| Python version | 3.14.0 |

| Test scenario | Status |
| --- | --- |
| Calculate annual compound interest | PASSED |
| Search for licence holders in California | PASSED |

The results apply specifically to the two verified BDD scenarios, rather than the entire repository.

## Technology Stack

| Technology | Version | Purpose |
| --- | --- | --- |
| Python | 3.14.0 | Core programming language |
| Playwright | 1.55.0 | Synchronous browser automation |
| Pytest | 9.0.0 | Test execution, fixtures and assertions |
| Pytest-BDD | 8.1.0 | Behaviour-Driven Development |
| Gherkin | 29.0.0 | Human-readable test scenarios |
| Page Object Model | — | Separation of test logic and browser interactions |
| CSV | Python standard library | External test data |
| Microsoft Power Pages | — | Power Platform application under test |
| Git / GitHub | — | Version control and source management |

Third-party Python dependencies are pinned in `requirements.txt`.

## Repository Structure

```text
Playwright-Demo/
├── data/
│   └── testdata.csv
├── features/
│   ├── interest_calculator.feature
│   └── license_lookup.feature
├── pages/
│   ├── __init__.py
│   ├── interest_calculator_page.py
│   └── license_lookup_page.py
├── steps/
│   ├── interest_calculator_steps.py
│   └── license_lookup_steps.py
├── tests/
│   ├── __init__.py
│   ├── test_bdd_steps.py
│   ├── test_interest_calculator_bdd.py
│   └── test_license_lookup.py
├── reports/
├── test_locators.py
├── requirements.txt
├── .gitignore
└── README.md
```

Generated Python bytecode, virtual environments, authentication files and newly generated reports are excluded through `.gitignore`.

Previously committed calculator screenshots remain available as existing test evidence.

## Framework Architecture

```mermaid
flowchart TD
    A[Python Playwright Framework] --> B[Interest Calculator]
    A --> C[Microsoft Power Pages]

    B --> D[Gherkin Feature]
    C --> E[Gherkin Feature]

    D --> F[Calculator BDD Test and Steps]
    E --> G[License Lookup BDD Test and Steps]

    F --> H[InterestCalculatorPage]
    G --> I[LicenseLookupPage]

    N[CSV Test Data] --> O[Parameterised Calculator Test]
    O --> H

    H --> J[Playwright Sync API]
    I --> J

    J --> K[Chromium Browser]

    K --> L[Calculator.net]
    K --> M[Microsoft Power Pages]

    F --> P[Exact Result Assertion]
    G --> Q[Search Results and Expanded State Assertions]

    F --> R[Screenshot Evidence]
    G --> R
```

### Page Object Model

The framework separates application-specific browser interactions from test execution and business scenarios.

#### InterestCalculatorPage

Responsible for:

- Calculator navigation
- Principal amount input
- Interest rate input
- Investment duration input
- Compounding frequency selection
- Resetting optional calculator inputs
- Calculation execution
- Ending balance retrieval
- Screenshot capture

The implementation uses CSS attribute selectors, role-based locators and regular-expression-filtered table rows.

#### LicenseLookupPage

Responsible for:

- Microsoft Power Pages navigation
- First name input
- Last name input
- Jurisdiction dropdown selection
- Search execution
- Search confirmation
- Authorisation expansion

The implementation primarily uses Playwright role-based locators to identify accessible application controls.

Dynamic regular-expression locators are used to identify authorisation buttons without hardcoding individual licence holders' names.

### Behaviour-Driven Development

Gherkin feature files describe expected application behaviour using Given, When and Then statements.

Pytest-BDD connects these scenarios to Python step definitions and application-specific page objects.

Each verified BDD scenario uses its own browser fixture, allowing the applications to be tested independently or within a combined Pytest execution.

### Data-Driven Testing

The framework also includes CSV-based test parameterisation.

Test records are loaded using Python's `csv.DictReader`, allowing multiple input combinations to be executed through the same calculator page object.

This functionality currently supports:

- Annual compounding
- Monthly compounding
- Semiannual compounding

Reliable expected-result validation for the CSV execution path remains under development.

## Automated Test Coverage

### Test 1 — Compound Interest Calculator

#### Business Scenario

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

#### Test Data

| Input | Value |
| --- | --- |
| Principal | $1,000 |
| Annual interest rate | 5% |
| Investment duration | 2 years |
| Compounding frequency | Annually |
| Expected ending balance | $1,102.50 |
| Actual ending balance | $1,102.50 |
| Test status | PASSED |

The expected ending balance is calculated using:

```text
A = P(1 + r/n)^(nt)

A = 1000 × (1 + 0.05)^2

A = 1102.50
```

Optional contributions, extra months, tax and inflation are reset to zero before executing the scenario to isolate the calculation.

The assertion removes currency symbols, commas and surrounding whitespace before comparing the actual and expected results for exact equality.

### Test 2 — Microsoft Power Pages Automation

#### Proof of Concept

This test demonstrates the ability to extend the existing Python Playwright framework to automate a genuine Microsoft Power Platform website.

The application under test is a publicly accessible Microsoft Power Pages website, formerly known as Power Apps Portals.

#### Business Scenario

```gherkin
Feature: Public License Lookup

  As a user of the Public License Lookup application
  I want to search for licence holders
  So that I can view their authorisation details

  Scenario: Search for licence holders in California
    Given I navigate to the Public License Lookup application
    When I enter "A" as the first name
    And I enter "B" as the last name
    And I select "California" as the jurisdiction
    And I click the Search button
    And I confirm the search
    Then search results should be displayed
    When I expand the first available authorisation
    Then the authorisation details should be visible
```

#### Test Data

| Input | Value |
| --- | --- |
| First name search | A |
| Last name search | B |
| Jurisdiction | California |
| Search results displayed | Verified |
| Authorisation expanded | Verified |
| Test status | PASSED |

#### Technical Implementation

The Power Pages automation demonstrates:

- Browser-based interaction with a Microsoft Power Platform application
- Role-based element identification
- Text input automation
- Native HTML dropdown selection
- Confirmation button interactions
- Dynamic search result locators
- Accessibility attribute assertions
- Screenshot evidence capture

The jurisdiction dropdown is selected using a reusable method:

```python
def select_jurisdiction(self, jurisdiction):
    self.jurisdiction_dropdown.select_option(label=jurisdiction)
```

This avoids hardcoding jurisdiction-specific option values and allows the method to support additional test scenarios.

Dynamic authorisation buttons are identified using:

```python
self.authorization_buttons = page.get_by_role(
    "button",
    name=re.compile(r"Show the \d+ authorizations? held by")
)
```

Search result visibility is validated using:

```python
expect(
    license_page.authorization_buttons.first
).to_be_visible(timeout=15000)
```

The expanded authorisation state is validated using:

```python
expect(
    license_page.authorization_buttons.first
).to_have_attribute("aria-expanded", "true")
```

This assertion verifies the expanded UI state rather than the correctness of underlying licence records or individual authorisation detail fields.

#### Technical Challenges and Resolution

During initial execution, the automated test encountered a timeout while waiting for the Continue button.

Investigation identified the missing jurisdiction selection as a potential cause. The page object, Gherkin scenario and BDD step definitions were extended to explicitly select California before submitting the search.

Following these changes, the automated scenario completed successfully.

#### Power Platform Compatibility

| Platform | Validation status |
| --- | --- |
| Microsoft Power Pages | Successfully tested |
| Power Apps Canvas applications | Not yet tested |
| Power Apps Model-driven applications | Not yet tested |
| Authenticated enterprise environments | Not yet tested |

The proof of concept establishes compatibility with Microsoft Power Pages, rather than all Microsoft Power Apps runtimes.

## Installation and Setup

### Prerequisites

- Python
- Git
- pip
- Internet connection

The verified local execution used Python 3.14.0 on macOS.

### Clone the Repository

```bash
git clone https://github.com/KayanatSuleman/Playwright-Demo.git
cd Playwright-Demo
```

### Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Install Playwright Chromium

```bash
python -m playwright install chromium
```

### Create the Reports Directory

```bash
mkdir -p reports
```

A clean installation on a separate environment has not yet been independently validated.

## Executing Automated Tests

### Execute the Interest Calculator Test

```bash
python -m pytest tests/test_bdd_steps.py -v -s
```

### Execute the Microsoft Power Pages Test

```bash
python -m pytest tests/test_license_lookup.py -v -s
```

### Execute Both Verified BDD Tests

```bash
python -m pytest tests/test_bdd_steps.py tests/test_license_lookup.py -v -s
```

### Successful Combined Execution

```text
collected 2 items

tests/test_bdd_steps.py::test_calculate_annual_compound_interest

Reset optional inputs to zero
Filled Principal with: 1000
Filled Interest Rate with: 5
Filled Years with: 2
Selected Compound Frequency: annually
Clicked Calculate button
Calculation result found: $1,102.50
Screenshot saved to: reports/1102.50.png

Verified result: Expected 1102.50, Got 1102.50

PASSED

tests/test_license_lookup.py::test_search_for_licence_holders_in_california

Power Pages test passed successfully
Screenshot saved to: reports/license_lookup_passed.png

PASSED

================ 2 passed in 17.52s ================
```

### Execute the Parameterised CSV Test

```bash
python -m pytest tests/test_interest_calculator_bdd.py::test_interest_calculator -v -s
```

The CSV execution path is currently under development and requires improvements to expected-result validation before its results can be treated as evidence of financial correctness.

### Execute the Standalone Locator Script

```bash
python test_locators.py
```

This script supports browser interaction and locator exploration rather than assertion-based testing.

A full unfiltered Pytest execution is not currently recommended because the legacy locator script executes browser interactions during import, and the CSV test module requires improvements to scenario registration.

## Test Evidence and Reporting

The framework captures screenshots and console execution logs to support result investigation.

| Application | Evidence |
| --- | --- |
| Interest Calculator | `reports/1102.50.png` |
| Microsoft Power Pages | `reports/license_lookup_passed.png` |

### Interest Calculator Screenshot

[View captured test evidence](reports/1102.50.png)

The calculator screenshot is captured before the final assertion.

### Microsoft Power Pages Screenshot

The Power Pages screenshot is captured after the final expanded-state assertion succeeds.

Generated Power Pages screenshots are retained locally rather than committed to GitHub because public search results may contain personal information.

Any published screenshots or demonstrations should redact licence holders' personal information.

## Data-Driven Test Coverage

The calculator framework contains the following additional CSV input combinations:

| Principal | Interest rate | Years | Compounding |
| --- | --- | --- | --- |
| $10,000 | 5% | 3 | Annually |
| $5,000 | 3% | 5 | Monthly |
| $12,000 | 4% | 2 | Semiannually |

The current CSV does not include an expected-result column, and optional calculator settings are not consistently reset.

The existing substring assertion can therefore produce a false positive. Improving this validation is a priority within the development roadmap.

## Development Roadmap

### Completed

- [x] Establish Python Playwright automation framework
- [x] Implement Behaviour-Driven Development
- [x] Implement Page Object Model
- [x] Implement CSV-based test parameterisation
- [x] Automate compound interest calculator
- [x] Implement exact financial result validation
- [x] Extend framework to Microsoft Power Pages
- [x] Implement dynamic role-based locators
- [x] Implement dropdown and confirmation interactions
- [x] Capture automated screenshot evidence
- [x] Execute multiple application-specific BDD scenarios
- [x] Successfully execute both verified BDD tests
- [x] Configure Git exclusions
- [x] Remove tracked Python cache files
- [x] Document framework architecture and execution

### Planned Improvements

- [ ] Implement GitHub Actions CI pipeline
- [ ] Implement automated HTML test reporting
- [ ] Configure headless and headed browser execution
- [ ] Implement shared browser fixtures
- [ ] Consolidate duplicate BDD step definitions
- [ ] Improve Pytest test discovery
- [ ] Add independently calculated CSV expected results
- [ ] Standardise optional calculator input resets
- [ ] Improve consent overlay handling
- [ ] Expand Power Pages assertion coverage
- [ ] Implement negative test scenarios
- [ ] Implement boundary value testing
- [ ] Implement cross-browser execution
- [ ] Separate curated evidence from generated reports
- [ ] Validate Canvas Power Apps compatibility
- [ ] Validate Model-driven Power Apps compatibility
- [ ] Establish an authenticated Power Platform testing approach

## Current Limitations

- Both applications depend on externally hosted websites.
- Browser execution currently uses headed Chromium.
- Continuous integration and automated HTML reporting have not yet been implemented.
- CSV expected-result validation requires improvement.
- Power Pages search results may change over time.
- The Power Pages proof of concept uses anonymous, read-only interactions.
- Canvas and Model-driven Power Apps compatibility remains unverified.

Testing against public applications is limited to individual, read-only functional test execution.

## Author

**Kayanat Suleman**

Software Development Engineer in Test (SDET)

Focused on software quality engineering, test automation, Behaviour-Driven Development, maintainable automation architecture and continuous improvement.

[GitHub Profile](https://github.com/KayanatSuleman)

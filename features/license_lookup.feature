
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

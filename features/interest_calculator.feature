
Feature: Interest Calculator

  Scenario: Calculate annual compound interest
    Given I open the Interest Calculator page
    When I enter 1000 as principal
    And I enter 5 as interest rate
    And I enter 2 as years
    And I select annually as compound frequency
    And I click Calculate
    Then I should see the result 1102.50

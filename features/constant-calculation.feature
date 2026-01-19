Feature: Constants & Calculations

Scenario: Successful create constant
    Given the user is logged in into the portal and on constant & calculation page
    When the user clicks on the attribute groups
    And the user clicks on the create button
    Then the user enters the value for the constant
    Then the user enters the description for the constant
    And the user clicks on the save button
    Then the user see the success message for constant creation

@regression
Scenario: Edit the constant
    Given the user is logged in into the portal and on constant & calculation page
    When the user clicks on the attribute groups
    When the user clicks on the search field
    Then the user enters the constant value
    Then the user clicks on the searched constant
    Then the user update the constant description
    And the user clicks on the save button
    And the user clicks yes button
    Then the user see the success message for updated constant

@smoke
Scenario: Successful create calculation
    Given the user is logged in into the portal and on constant & calculation page
    When the user clicks on the attribute groups
    And the user clicks on the calculations tab
    Then the user clicks on the Create button
    Then the user enters the name of the calculation
    Then the user enters the description for the calculation
    And create a valid calculation formula
    And the user clicks on the save button
    Then the user see the success message for calculation creation
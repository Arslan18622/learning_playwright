Feature: Login Functionality

  @smoke @regression
  Scenario: Successful login 1
    Given the user is on the Login page
    When the user enters credentials
    Then that the rider panel label exists
    Then the logout button is visible

  @smoke @regression
  Scenario: Successful login 2
    Given the user is on the Login page
    When the user enters credentials
    Then the logout button is visible

  @smoke @regression
  Scenario: Successful login 3
    Given the user is on the Login page
    When the user enters credentials
    Then that the rider panel label exists
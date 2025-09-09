Feature: Group Module
@smoke
Scenario: Successful create group
  Given the user is logged in into the portal and on Groups page
  When the user clicks on create button
  When the user enter the Group name
  When the user enter the Group Description
  When the user enter the store code
  Then the search results should be visible
  Then the user select store
  And the user clicks on the left icon
  And the user clicks on the save button
  Then the user see success message for group creation

  @regression
  Scenario: Search for created group
    Given the user is logged in into the portal and on Groups page
    When the user clicks on the search field
    Then the user enters the group name
    And the user selects the newly created group
    And the user clicks on the close button
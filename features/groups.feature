Feature: Group Module

Background:
    Given the user is logged in into the portal and on Groups page

@smoke
Scenario: Successful create group

  When the user clicks on create button
  When the user enter the Group name
  When the user enter the Group Description
  When the user enter the store code
  Then the search results should be visible
  Then the user select store
  And the user clicks on the left icon
  And the user clicks on the save button
  Then the user see success message for group creation

@smoke
Scenario: Search for created group
  When the user clicks on the search field
  Then the user enters the group name
  And verify that newly created group exist in search list

@regression
Scenario: Delete the created group
  When the user clicks on the search field
  Then the user enters the group name
  And verify that newly created group exist in search list
  Then the user clicks on the searched group
  And the user clicks on the Delete button
  And the user clicks on the Yes button
  Then the user see the success message for group deletion

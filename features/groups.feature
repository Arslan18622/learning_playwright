Feature: Group Module

Background:
    Given the user is logged in into the portal and on Groups page
#@regression
Scenario: Sorting the group list
  When the user clicks on the A-Z button
  When the user clicks on the Z-A button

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
  Given prerequisite scenario "tests/test_groups.py::test_successful_create_group" passed
  When the user clicks on the search field
  Then the user enters the group name
  And verify that newly created group exist in search list

@smoke
Scenario: Edit the created group
  Given prerequisite scenario "tests/test_groups.py::test_successful_create_group" passed
  When the user clicks on the search field
  Then the user enters the group name
  And verify that newly created group exist in search list
  Then the user clicks on the searched group
  And the user clicks on the edit description icon
  Then the user update the group description
  And the user clicks on the save button
  Then the user see the success message for updated group


@smoke
Scenario: Delete the created group
  Given prerequisite scenario "tests/test_groups.py::test_successful_create_group" passed
  When the user clicks on the search field
  Then the user enters the group name
  And verify that newly created group exist in search list
  Then the user clicks on the searched group
  And the user clicks on the Delete button
  And the user clicks on the Yes button
  Then the user see the success message for group deletion





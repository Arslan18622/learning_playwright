Feature: Groups

Background:
    Given the user is logged in into the portal and on Groups page

@regression
Scenario: Verify ascending order
  Then verify the ascending order

@regression
Scenario: Verify descending order
  When the user clicks on the Z-A button
  Then verify the descending order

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

@regression
Scenario: Search for existing group
  When the user clicks on the search field
  Then the user enters the existing group name
  And verify that existing group in search list

@regression
Scenario: Edit the created group
  Given prerequisite scenario "tests/test_groups.py::test_successful_create_group" passed
  When the user clicks on the search field
  Then the user enters the group name
  Then the user clicks on the searched group
  And the user clicks on the edit description icon
  Then the user update the group description
  And the user clicks on the save button
  Then the user see the success message for updated group


@regression
Scenario: Delete the created group
  Given prerequisite scenario "tests/test_groups.py::test_successful_create_group" passed
  When the user clicks on the search field
  Then the user enters the group name
  Then the user clicks on the searched group
  And the user clicks on the Delete button
  And the user clicks on the Yes button
  Then the user see the success message for group deletion





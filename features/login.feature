Feature: Login
@smoke
Scenario: Successful login
  Given the user is on the Login page
  When the user clicks on Login with SSO button
  When the user enters the email
  When the user clicks on Next button
  When the user enters the password
  When the user click on Sign in button
  When the user clicks on Yes button
  Then the ASDA logo should be visible









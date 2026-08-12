
Feature: Login Functionality using excel data
# Test-Case-1
  Scenario: Login with credentials from Excel
    Given I launch Chrome browser
    When I open the OrangeHRM Homepage
    And I read login data from Excel file 
    Then I perform login tests for each row and close   
    And Validate successful login for valid credentials
    And Validate error message for invalid credentials

# Test-Case-3
  Scenario: Validate presence of login fields
    Given I launch Chrome browser
    When I open the OrangeHRM Homepage
    Then Username and password fields must be visible and enabled

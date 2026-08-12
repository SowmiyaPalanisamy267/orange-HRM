Feature: Forgot Password Functionality
  #Test-Case-7
  Scenario: Verify "Forgot Password" link functionality
    # Given I launch Chrome browser
    When I open the OrangeHRM Homepage
    And I click the Forgot Password link
    And I enter a registered username and submit
    Then A confirmation message should appear

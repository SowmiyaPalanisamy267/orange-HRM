Feature: Home Page Accessibility
# Test-Case-2
  Scenario: Verify that the home URL is accessible
    # Given I launch Chrome browser
    When I open the OrangeHRM Homepage
    Then The home page should load without error
    
# Test-Case-4
Scenario: Verify visibility and clickability of main menu items after login
    # Given I launch Chrome browser
    When I open the OrangeHRM Homepage
    And I login with valid credentials
    Then Each main menu item should be visible and clickable

#Test-Case-8
Scenario: Validate the presence of menu items under “My Info”
  When I open the OrangeHRM Homepage
  And I login with valid credentials
  Then I navigate to My info and check the menu items and should open the corresponding page when clicked



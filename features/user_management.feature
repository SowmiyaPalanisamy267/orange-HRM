Feature: User Management
@user
#Test-Case-5
  Scenario Outline: Create a new user, validate login, and save details
    # Given I launch Chrome browser
    When I open the OrangeHRM Homepage
    And I login with valid credentials
    And I navigate to User Management
    And I add a new user with first name <FirstName> last name <LastName> username <Username> password <Password>
    And I save the new user details to JSON
    And I log out of the system
    And I login with the newly created user from JSON
    Then The new user should be created successfully and able to log in    

    Examples:
      | FirstName | LastName | Username   | Password   |
      | Sowmiya   | test     |Sowmiya     | Pass@12345 |

  #Test-Case-6
  Scenario: Verify that the newly created user appears in Admin listing
    # Given I launch Chrome browser
    When I open the OrangeHRM Homepage
    And I login with valid credentials
    And I navigate to Admin User Management 
    And I search for the newly created user from JSON
    Then The new user record should be found in the user listing

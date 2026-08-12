Feature: Claim Management
#Test-Case-10
  Scenario: Initiate a claim request
    # Given I launch Chrome browser
    When I open the OrangeHRM Homepage
    And I login with valid credentials
    And I navigate to the Claim section
    And I assign claim to an employee with valid details
    Then The claim should be assigned successfully
    And The assigned claim should appear in the employee's claim records
    
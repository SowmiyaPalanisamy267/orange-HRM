Feature: Leave Management

#Test-Case-9
  Scenario: Assign leave to an employee and verify assignment
    # Given I launch Chrome browser
    When I open the OrangeHRM Homepage
    And I login with valid credentials
    And I navigate to the Assign Leave page
    And I assign employee "CAN - Bereavement" leave from "2026-08-12" to "2026-08-13"
    Then The leave should be assigned successfully
    And The assigned leave should appear in the employeesleave records

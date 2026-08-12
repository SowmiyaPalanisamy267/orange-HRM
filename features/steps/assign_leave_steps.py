from behave import when, then
from pages.leave_page import LeavePage
import json

@when("I navigate to the Assign Leave page")
def step_impl(context):
    leave_page = LeavePage(context.driver)
    leave_page.navigate_to_assign_leave()

@when('I assign employee "{leave_type}" leave from "{from_date}" to "{to_date}"')
def step_impl(context, leave_type, from_date, to_date):
    with open("testdata/latest_user.json", "r") as file:
        user_data = json.load(file)
    employee = user_data["employee_name"]
    leave_page = LeavePage(context.driver)
    leave_page.assign_leave(employee, leave_type, from_date, to_date)
    context.employee_name = employee

@then("The leave should be assigned successfully")
def step_impl(context):
    leave_page = LeavePage(context.driver)
    assert leave_page.verify_success()

@then("The assigned leave should appear in the employeesleave records")
def step_impl(context):
    leave_page = LeavePage(context.driver)
    assert leave_page.verify_leave_in_records(context.employee_name)

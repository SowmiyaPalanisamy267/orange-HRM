from behave import when, then
from pages.claim_page import ClaimPage
import json
from environment import take_screenshot

@when("I navigate to the Claim section")
def step_navigate_claim(context):
    page = ClaimPage(context.driver)
    page.navigate_to_claim()

@when("I assign claim to an employee with valid details")
def step_assign_claim(context):
    with open("testdata/latest_user.json", "r") as f:
        creds = json.load(f)
    employee = creds["employee_name"]  

    page = ClaimPage(context.driver)
    page.assign_claim(employee)
    context.employee_name = employee
    take_screenshot(context, "claim created")
    context.employee_name = employee

@then("The claim should be assigned successfully")
def step_verify_claim(context):
    page = ClaimPage(context.driver)
    toast_text = page.get_toast_message()
    assert toast_text, "Toast message not displayed"
    take_screenshot(context, "toast message")

    ref_id = page.get_reference_id()
    assert ref_id, "No Reference ID generated"
    context.reference_id = ref_id
    take_screenshot(context, "claim created with id")

@then("The assigned claim should appear in the employee's claim records")
def step_verify_claim_records(context):
    page = ClaimPage(context.driver)
    ref_id = context.reference_id
    result = page.search_claim_by_ref(ref_id)
    assert result.text.strip() == ref_id, f"Reference ID {ref_id} not found"
    take_screenshot(context, "claim record found")

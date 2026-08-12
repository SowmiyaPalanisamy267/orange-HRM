# steps/login_steps.py
import openpyxl
from datetime import datetime
from behave import given, when, then
from pages.login_page import LoginPage
from locators.locators import Locators
from environment import take_screenshot

@given("I launch Chrome browser")
def launch_browser(context):
    # Driver initialization handled in environment.py
    pass

@when("I open the OrangeHRM Homepage")
def step_open_homepage(context):
    page = LoginPage(context.driver)
    page.open_homepage()

@when("I read login data from Excel file")
def step_read_login_data(context):
    context.workbook = openpyxl.load_workbook("C://Users//Orange_HRM//testdata//login_data.xlsx")
    context.sheet = context.workbook["Sheet1"]

    context.data = []
    for row_index in range(2, context.sheet.max_row + 1):
        username = context.sheet.cell(row=row_index, column=6).value
        password = context.sheet.cell(row=row_index, column=7).value
        context.data.append((row_index, username, password))

@then("I perform login tests for each row and close")
def step_perform_login_tests(context):
    page = LoginPage(context.driver)

    for row_index, username, password in context.data:
        page.open_homepage()
        page.login(username, password)

        Test_result = "FAIL"
        try:
            if page.is_dashboard_displayed():
                Test_result = "PASS"
                take_screenshot(context, "login success")
                print(f"Login successful for {username}")
                page.logout()
        except Exception:
            error_message = page.get_error_message()
            take_screenshot(context, "login fail")
            print(f"Login failed for {username} — Error: {error_message}")
            assert error_message == "Invalid credentials", f"Expected 'Invalid credentials' but got '{error_message}'"

        # Write results back to Excel
        context.sheet.cell(row=row_index, column=1).value = row_index - 1
        context.sheet.cell(row=row_index, column=2).value = f"Guvi-{row_index:02}"
        context.sheet.cell(row=row_index, column=4).value = datetime.now().strftime("%d-%m-%Y")
        context.sheet.cell(row=row_index, column=8).value = Test_result

    context.workbook.save("C://Users//colon//Desktop//printout//Sowmiya//Orange_HRM - Copy//testdata//login_data.xlsx")

@then("Validate successful login for valid credentials")
def step_success_login(context):
    for row_index, username, _ in context.data:
        test_result = context.sheet.cell(row=row_index, column=8).value
        if test_result == "PASS":
            take_screenshot(context, "valid login")
            print(f"Valid login confirmed for {username}")

@then("Validate error message for invalid credentials")
def step_validate_error_message(context):
    for row_index, username, _ in context.data:
        test_result = context.sheet.cell(row=row_index, column=8).value
        if test_result == "FAIL":
            take_screenshot(context, "invalid login")
            print(f"Invalid login confirmed for {username}")

@then("Username and password fields must be visible and enabled")
def step_validate_login_fields(context):
    page = LoginPage(context.driver)
    assert page.is_displayed(Locators.USERNAME_FIELD), "Username field is not visible"
    assert page.is_displayed(Locators.PASSWORD_FIELD), "Password field is not visible"
    print("Username and password fields are visible and enabled for input")

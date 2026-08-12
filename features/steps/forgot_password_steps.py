import json
from behave import when, then
from pages.ForgotPasswordPage import ForgotPasswordPage
from environment import take_screenshot

@when("I click the Forgot Password link")
def step_click_forgot_password(context):
    page = ForgotPasswordPage(context.driver)
    page.click_forgot_password()

@when("I enter a registered username and submit")
def step_enter_username(context):
    with open("testdata/latest_user.json", "r") as f:
        creds = json.load(f)
    username = creds["username"]

    page = ForgotPasswordPage(context.driver)
    page.enter_username_and_submit(username)
    take_screenshot(context, "password reset")
    print(f"✅ Submitted password reset for user: {username}")

@then("A confirmation message should appear")
def step_confirm_message(context):
    page = ForgotPasswordPage(context.driver)
    message = page.get_confirmation_message()

    assert "Reset Password link sent successfully" in message or "Password reset" in message, \
        f"Expected confirmation message but got '{message}'"
    take_screenshot(context, "confirmation for password reset")
    print("Password reset confirmation message displayed successfully")

# steps/user_management_steps.py
import json
from behave import when, then
from selenium.webdriver.support.ui import WebDriverWait
from pages.usermanagement_page import UserManagementPage
from locators.locators import Locators
from environment import take_screenshot
from selenium.webdriver.support import expected_conditions as EC
import time

@when("I navigate to User Management")
def step_navigate_user_management(context):
    page = UserManagementPage(context.driver)
    page.navigate_to_add_employee()

@when("I add a new user with first name {FirstName} last name {LastName} username {Username} password {Password}")
def step_add_new_user(context, FirstName, LastName, Username, Password):
    page = UserManagementPage(context.driver)
    page.add_new_user(FirstName, LastName, Username, Password)
    context.new_username = Username
    context.new_password = Password
    context.first_name = FirstName
    context.last_name = LastName
    take_screenshot(context, "New user added successfully")

@when("I save the new user details to JSON")
def step_save_user_json(context):
    user_data = {
        "username": context.new_username,
        "password": context.new_password,
        "employee_name": f"{context.first_name} {context.last_name}"
    }
    with open("testdata/latest_user.json", "w") as f:
        json.dump(user_data, f)
    print(f"User details saved to JSON: {user_data}")

@when("I log out of the system")
def step_logout(context):
    page = UserManagementPage(context.driver)
    page.logout()
    take_screenshot(context, "Logged out successfully")

@when("I login with the newly created user from JSON")
def step_login_new_user(context):
    with open("testdata/latest_user.json", "r") as f:
        creds = json.load(f)
    page = UserManagementPage(context.driver)
    page.login(creds["username"], creds["password"])
    context.new_username = creds["username"]
    context.new_password = creds["password"]
    take_screenshot(context, "Logged in with new user")

@then("The new user should be created successfully and able to log in")
def step_validate_new_user_login(context):
    page = UserManagementPage(context.driver)
    page.click_dashboard_menu()
    assert page.is_dashboard_displayed(), "Login failed for new user"
    take_screenshot(context, "Dashboard displayed successfully")

@when("I navigate to Admin User Management")
def step_navigate_admin(context):
    page = UserManagementPage(context.driver)
    page.navigate_admin_user_management()
    take_screenshot(context, "Navigated to Admin → User Management → Users")

@when("I search for the newly created user from JSON")
def step_search_user(context):
    with open("testdata/latest_user.json", "r") as f:
        creds = json.load(f)
    context.search_username = creds["username"]

    page = UserManagementPage(context.driver)
    page.search_user(context.search_username)
    time.sleep(2)  # Allow time for input processing
    take_screenshot(context, "searching_user")
    print(f" Searching for user: {context.search_username}")

@then("The new user record should be found in the user listing")
def step_verify_user_in_list(context):   
    page = UserManagementPage(context.driver)
    assert page.verify_user_in_list(context.search_username), f"User {context.search_username} not found in Admin list"
    print(f"User '{context.search_username}' found in Admin user management list")
    take_screenshot(context, f"UserFound_{context.search_username}")
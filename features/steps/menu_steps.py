# steps/home_login_steps.py
from behave import when, then
from pages.login_page import LoginPage
from pages.menu_page import MenuPage
from environment import take_screenshot

@then("The home page should load without error")
def step_homepage(context):
    page = LoginPage(context.driver)
    page.verify_homepage_loaded()
    take_screenshot(context, "Home page success")

@when("I login with valid credentials")
def step_login(context):
    page = LoginPage(context.driver)
    page.login("Admin", "admin123")
    assert page.is_dashboard_displayed(), "Dashboard not displayed after login"
    take_screenshot(context, "Logged in successfully with valid credentials")

@then("Each main menu item should be visible and clickable")
def step_main_menu(context):
    page = MenuPage(context.driver)
    expected_menus = ["Admin", "PIM", "Leave", "Time", "Recruitment", "My Info", "Performance", "Dashboard"]
    page.verify_main_menu_items(expected_menus)
    for menu in expected_menus:
        take_screenshot(context, f"MainMenu_{menu.replace(' ', '_')}")

@then("I navigate to My info and check the menu items and should open the corresponding page when clicked")
def step_my_info(context):
    page = MenuPage(context.driver)
    expected_submenus = {
        "Personal Details": "personal",
        "Contact Details": "contact",
        "Emergency Contacts": "emergency",
        "Dependents": "dependents",
        "Immigration": "immigration",
        "Job": "job",
        "Salary": "salary",
        "Report-to": "report",
        "Qualifications": "qualifications",
        "Memberships": "membership"
    }
    page.verify_my_info_submenus(expected_submenus)
    for menu in expected_submenus.keys():
        take_screenshot(context, f"MyInfo_{menu.replace(' ', '_')}")

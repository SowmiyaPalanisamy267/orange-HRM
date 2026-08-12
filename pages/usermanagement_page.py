
import random
import time
from pages.base_page import BasePage
from locators.locators import Locators
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

class UserManagementPage(BasePage):

    def navigate_to_add_employee(self):
        self.click(Locators.PIM_MENU)
        self.click(Locators.ADD_EMPLOYEE_MENU)

    def add_new_user(self, firstname, lastname, username, password):
        self.type(Locators.FIRSTNAME_FIELD, firstname)
        self.type(Locators.LASTNAME_FIELD, lastname)

        employee_id_field = self.driver.find_element(*Locators.EMPLOYEE_ID_FIELD)
        employee_id_field.clear()
        employee_id_field.send_keys(str(random.randint(1000, 9999)))

        self.click(Locators.CREATE_LOGIN_TOGGLE)
        self.type(Locators.USERNAME_FIELD, username)
        self.type(Locators.PASSWORD_FIELD, password)
        self.type(Locators.CONFIRM_PASSWORD_FIELD, password)
        self.click(Locators.SAVE_BUTTON)

        assert self.is_displayed(Locators.PERSONAL_DETAILS_SECTION), "Personal Details section not visible"

    def logout(self):
        self.click(Locators.PROFILE_MENU)
        self.click(Locators.LOGOUT_LINK)

    def login(self, username, password):
        self.type(Locators.LOGIN_USERNAME, username)
        self.type(Locators.LOGIN_PASSWORD, password)
        self.click(Locators.LOGIN_BUTTON)

    def click_dashboard_menu(self):
        self.click(Locators.DASHBOARD_MENU)

    def verify_dashboard_loaded(self):
        text = self.get_text(Locators.DASHBOARD_HEADER)
        assert text.strip() == "Dashboard", f"Expected 'Dashboard' but got '{text}'"
        return True

    def is_dashboard_displayed(self):
        return self.get_text(Locators.DASHBOARD_HEADER) == "Dashboard"

    def navigate_admin_user_management(self):
        self.click(Locators.ADMIN_MENU)
        self.click(Locators.USER_MGMT_MENU)
        self.click(Locators.USERS_MENU)

    def search_user(self, username):
        
        search_field = self.wait.until(EC.visibility_of_element_located(Locators.SEARCH_USERNAME_FIELD))
        search_field.clear()
        search_field.send_keys(username)
        time.sleep(5)
        
        search_btn = self.wait.until(EC.element_to_be_clickable(Locators.SEARCH_BUTTON))
        search_btn.click()
        time.sleep(3)

    def verify_user_in_list(self, username):
        employee_cell = self.wait.until(EC.visibility_of_element_located((By.XPATH, f"//div[@role='row']//div[normalize-space(text())='{username}']")))
        return employee_cell.is_displayed()

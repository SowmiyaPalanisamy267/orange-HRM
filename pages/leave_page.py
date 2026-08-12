from pages.base_page import BasePage
from locators.locators import Locators
from selenium.webdriver.common.by import By
from datetime import datetime  
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
import time
class LeavePage(BasePage):

    def navigate_to_assign_leave(self):
        self.click(Locators.LEAVE_MENU)
        self.click(Locators.ASSIGN_LEAVE)

    def assign_leave(self, employee, leave_type, from_date, to_date):
        # Select Employee
        self.type(Locators.EMPLOYEE_FIELD, employee[:3])
        time.sleep(2)
        # Wait for exact employee option
        employee_option = self.wait.until(EC.element_to_be_clickable((
                    By.XPATH,
                    f"//div[@role='option']"
                    f"//*[normalize-space()='{employee}']")))

        print("Employee option:", repr(employee_option.text))

        employee_option.click()

        print(f"Selected employee: {employee}")
            
        self.click(Locators.LEAVE_TYPE_DROPDOWN)
        self.click((By.XPATH, f"//div[@role='option' and normalize-space()='{leave_type}']"))

        # Convert feature-file dates (yyyy-mm-dd) to OrangeHRM format (yyyy-dd-mm)
        orange_from_date = datetime.strptime(from_date, "%Y-%m-%d").strftime("%Y-%d-%m")
        orange_to_date = datetime.strptime(to_date, "%Y-%m-%d").strftime("%Y-%d-%m")

        # From Date
        from_date_field = self.wait.until(EC.visibility_of_element_located(Locators.FROM_DATE_FIELD))
        from_date_field.click()
        from_date_field.send_keys(Keys.CONTROL, "a")
        from_date_field.send_keys(Keys.BACKSPACE)
        from_date_field.send_keys(orange_from_date)
        from_date_field.send_keys(Keys.TAB)

        # To Date
        to_date_field = self.wait.until(EC.visibility_of_element_located(Locators.TO_DATE_FIELD))
        to_date_field.click()
        to_date_field.send_keys(Keys.CONTROL, "a")
        to_date_field.send_keys(Keys.BACKSPACE)
        to_date_field.send_keys(orange_to_date)
        to_date_field.send_keys(Keys.TAB)

        # Partial Days
        self.click(Locators.PARTIAL_DAYS)
        self.click((By.XPATH, "//div[@role='option' and normalize-space()='All Days']"))

        # Duration
        self.click(Locators.DURATION)
        self.click((By.XPATH, "//div[@role='option' and normalize-space()='Half Day - Morning']"))

        # Assign button
        self.click(Locators.ASSIGN_BUTTON)
        # Handle browser alert
        ok_button = self.wait.until(EC.element_to_be_clickable(Locators.ALERT_OK))
        ok_button.click()
        print("Leave assigned successfully")

    def verify_success(self):
        return self.is_displayed(Locators.TOAST_MESSAGE)

    def verify_leave_in_records(self, employee_name):
        self.click(Locators.LEAVE_MENU)
        self.click(Locators.LEAVE_LIST)
        self.type(Locators.EMPLOYEE_SEARCH, employee_name[:3])
        options = self.wait.until(EC.presence_of_all_elements_located((By.XPATH,f"//div[@role='option']//*[normalize-space()='{employee_name}']")))
        for option in options:
            print("Option:", repr(option.text))

            if option.text.strip() ==employee_name.strip():
                option.click()
                print(f"Selected employee: {employee_name}")
                break
        else:
            raise AssertionError(f"Employee '{employee_name}' was not found in dropdown")
        self.click(Locators.STATUS_DROPDOWN)
        self.click((By.XPATH, "//div[@role='listbox']//span[normalize-space()='Scheduled']"))
        self.click(Locators.SEARCH_BUTTON)
        return self.is_displayed(
            (By.XPATH, f"//div[contains(@class,'oxd-table-body')]//div[normalize-space()='{employee_name}']")
        )
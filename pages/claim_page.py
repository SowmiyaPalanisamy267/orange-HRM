from pages.base_page import BasePage
from locators.locators import Locators
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time


class ClaimPage(BasePage):

    def navigate_to_claim(self):
        self.click(Locators.CLAIM_MENU)
        self.click(Locators.ASSIGN_CLAIM)

    def assign_claim(self, employee):
        self.type(Locators.EMPLOYEE_FIELD, employee[:3])
        time.sleep(2)

        options = self.wait.until(
            EC.presence_of_all_elements_located(Locators.DROPDOWN_OPTIONS)
        )
        for option in options:
            if option.text.strip() == employee.strip():
                option.click()
                break

        self.click(Locators.EVENT_DROPDOWN)
        self.click(Locators.EVENT_OPTION)

        self.click(Locators.CURRENCY_DROPDOWN)
        self.click(Locators.CURRENCY_OPTION)

        self.click(Locators.CREATE_BUTTON)

    def get_toast_message(self):
        return self.get_text(Locators.TOAST)

    def get_reference_id(self):
        ref_field = self.wait.until(EC.visibility_of_element_located(Locators.REF_FIELD))
        self.wait.until(lambda d: ref_field.get_attribute("value") != "")
        return ref_field.get_attribute("value")

    def search_claim_by_ref(self, ref_id):
        self.click(Locators.EMPLOYEE_CLAIMS_TAB)
        self.type(Locators.REF_FIELD, ref_id)

        option = self.wait.until(EC.element_to_be_clickable((By.XPATH, f"//div[@role='option' and normalize-space()='{ref_id}']")))
        option.click()

        self.click(Locators.SEARCH_BUTTON)
        return self.wait.until(EC.visibility_of_element_located(Locators.CLAIM_RESULT(ref_id)))

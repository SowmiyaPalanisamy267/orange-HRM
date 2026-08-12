from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        return element

    def type(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)
        return element

    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def is_displayed(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.is_displayed()

    
    def select_from_dropdown_by_text(self, dropdown_locator, option_text):
        """Click a dropdown and select an option by visible text."""
        self.click(dropdown_locator)
        option = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, f"//div[@role='option' and normalize-space()='{option_text}']"))
        )
        option.click()
        return option

    def wait_for_toast(self, locator):
        
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text.strip()

    def get_input_value(self, locator):        
        field = self.wait.until(EC.visibility_of_element_located(locator))
        self.wait.until(lambda d: field.get_attribute("value") != "")
        return field.get_attribute("value")

# pages/HomePage.py
from pages.base_page import BasePage
from locators.locators import Locators

class HomePage(BasePage):

    def verify_homepage_loaded(self):
        current_url = self.driver.current_url
        assert "opensource-demo.orangehrmlive.com" in current_url, f"Expected OrangeHRM home URL but got {current_url}"
        assert self.is_displayed(Locators.USERNAME_FIELD), "Home page did not load correctly — username field missing"

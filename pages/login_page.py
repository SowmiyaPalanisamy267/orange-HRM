from pages.base_page import BasePage
from locators.locators import Locators

class LoginPage(BasePage):

    def open_homepage(self):
        self.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    def login(self, username, password):
        self.type(Locators.USERNAME_FIELD, username)
        self.type(Locators.PASSWORD_FIELD, password)
        self.click(Locators.LOGIN_BUTTON)

    def is_dashboard_displayed(self):
        return self.get_text(Locators.DASHBOARD_HEADER) == "Dashboard"

    def logout(self):
        self.click(Locators.USER_DROPDOWN)
        self.click(Locators.LOGOUT_LINK)

    def get_error_message(self):
        return self.get_text(Locators.ERROR_MESSAGE)
    
    def verify_homepage_loaded(self):
        current_url = self.driver.current_url
        assert "opensource-demo.orangehrmlive.com" in current_url, f"Expected OrangeHRM home URL but got {current_url}"
        assert self.is_displayed(Locators.USERNAME_FIELD), "Home page did not load correctly — username field missing"
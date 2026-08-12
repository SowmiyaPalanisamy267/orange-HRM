from pages.base_page import BasePage
from locators.locators import Locators

class ForgotPasswordPage(BasePage):

    def click_forgot_password(self):
        self.click(Locators.FORGOT_PASSWORD_LINK)

    def enter_username_and_submit(self, username):
        self.type(Locators.USERNAME_FIELD, username)
        self.click(Locators.RESET_BUTTON)

    def get_confirmation_message(self):
        return self.get_text(Locators.CONFIRMATION_MESSAGE)

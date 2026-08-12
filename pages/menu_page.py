from pages.base_page import BasePage
from locators.locators import Locators
from selenium.webdriver.support import expected_conditions as EC

class MenuPage(BasePage):

    def verify_main_menu_items(self, menus):
        for menu in menus:
            element = self.wait.until(EC.element_to_be_clickable(Locators.MENU_ITEM(menu)))
            assert element.is_displayed(), f"Menu '{menu}' is not visible"
            assert element.is_enabled(), f"Menu '{menu}' is not clickable"
            element.click()

    def verify_my_info_submenus(self, submenus):
        self.click(Locators.MY_INFO_MENU)

        for menu, fragment in submenus.items():

            element = self.wait.until(EC.element_to_be_clickable(Locators.SUBMENU_ITEM(menu)))  
            assert element.is_displayed(), f"Menu '{menu}' is not visible"
            assert element.is_enabled(), f"Menu '{menu}' is not clickable"
            element.click()
            self.wait.until(lambda driver: fragment in driver.current_url.lower())
            current_url = self.driver.current_url
            assert fragment in current_url.lower(), f"Expected URL to contain '{fragment}' but got '{current_url}'"
            self.click(Locators.MY_INFO_MENU)
        
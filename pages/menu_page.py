"""Side menu navigation."""
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class MenuPage(BasePage):
    MENU = (AppiumBy.ACCESSIBILITY_ID, "test-Menu")
    CLOSE = (AppiumBy.ACCESSIBILITY_ID, "test-Close")
    LOGOUT = (AppiumBy.ACCESSIBILITY_ID, "test-LOGOUT")
    RESET = (AppiumBy.ACCESSIBILITY_ID, "test-RESET APP STATE")
    ALL_ITEMS = (AppiumBy.ACCESSIBILITY_ID, "test-ALL ITEMS")

    def open(self):
        self.click(self.MENU)
        self.find(self.CLOSE)

    def logout(self):
        self.click(self.LOGOUT)

    def reset(self):
        self.click(self.RESET)
        self.wait.until(EC.invisibility_of_element_located(self.CLOSE))

    def all_items(self):
        self.click(self.ALL_ITEMS)

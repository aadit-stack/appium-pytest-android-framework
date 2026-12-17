"""Order confirmation."""
from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):
    CONTENT = (AppiumBy.ACCESSIBILITY_ID, "test-CHECKOUT: COMPLETE!")
    BACK_HOME = (AppiumBy.ACCESSIBILITY_ID, "test-BACK HOME")

    def is_loaded(self):
        return self.is_displayed(self.CONTENT)

    def back_home(self):
        self.click(self.BACK_HOME)

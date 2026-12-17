"""Order overview before payment confirmation."""
from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


class CheckoutOverviewPage(BasePage):
    CONTENT = (AppiumBy.ACCESSIBILITY_ID, "test-CHECKOUT: OVERVIEW")
    SUBTOTAL = (AppiumBy.XPATH, '//android.widget.TextView[starts-with(@text,"Item total: ")]')
    FINISH = (AppiumBy.ACCESSIBILITY_ID, "test-FINISH")

    def subtotal_text(self):
        self.find(self.CONTENT)
        return self.scroll_to(self.SUBTOTAL, self.CONTENT).text

    def finish(self):
        self.find(self.CONTENT)
        self.scroll_to(self.FINISH, self.CONTENT).click()

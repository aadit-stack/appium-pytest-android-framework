"""Checkout address form."""
from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


class CheckoutInfoPage(BasePage):
    FIRST_NAME = (AppiumBy.ACCESSIBILITY_ID, "test-First Name")
    LAST_NAME = (AppiumBy.ACCESSIBILITY_ID, "test-Last Name")
    POSTAL_CODE = (AppiumBy.ACCESSIBILITY_ID, "test-Zip/Postal Code")
    CONTINUE = (AppiumBy.ACCESSIBILITY_ID, "test-CONTINUE")
    CANCEL = (AppiumBy.ACCESSIBILITY_ID, "test-CANCEL")
    ERROR = (AppiumBy.XPATH, '//*[@content-desc="test-Error message"]/android.widget.TextView')

    def submit(self, first_name, last_name, postal_code):
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.POSTAL_CODE, postal_code)
        self.hide_keyboard()
        self.click(self.CONTINUE)

    def error_text(self):
        return self.get_text(self.ERROR)

    def cancel(self):
        self.click(self.CANCEL)

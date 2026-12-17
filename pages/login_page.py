"""Login screen."""
from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (AppiumBy.ACCESSIBILITY_ID, "test-Username")
    PASSWORD = (AppiumBy.ACCESSIBILITY_ID, "test-Password")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")
    ERROR_MESSAGE = (
        AppiumBy.XPATH,
        '//*[@content-desc="test-Error message"]/android.widget.TextView',
    )

    def login(self, username: str, password: str):
        self.type_text(self.USERNAME, username)
        self.type_text(self.PASSWORD, password)
        self.hide_keyboard()
        self.click(self.LOGIN_BUTTON)

    def error_text(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    def is_loaded(self):
        return self.is_displayed(self.LOGIN_BUTTON)

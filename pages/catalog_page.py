"""Product catalog screen (shown after a successful login)."""
from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


class CatalogPage(BasePage):
    # TODO: confirm in Appium Inspector
    TITLE = (AppiumBy.XPATH, '//android.widget.TextView[@text="PRODUCTS"]')

    def is_loaded(self) -> bool:
        return self.is_displayed(self.TITLE, timeout=10)

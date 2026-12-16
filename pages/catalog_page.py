"""Product catalog screen (shown after a successful login)."""
from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


class CatalogPage(BasePage):
    PRODUCT_LIST = (AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS")

    def is_loaded(self) -> bool:
        return self.is_displayed(self.PRODUCT_LIST, timeout=10)

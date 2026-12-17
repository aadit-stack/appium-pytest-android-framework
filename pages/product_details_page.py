"""Product details for the selected inventory item."""
from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


class ProductDetailsPage(BasePage):
    DESCRIPTION = (AppiumBy.ACCESSIBILITY_ID, "test-Description")
    DESCRIPTION_LINES = (AppiumBy.CLASS_NAME, "android.widget.TextView")
    PRICE = (AppiumBy.ACCESSIBILITY_ID, "test-Price")
    SCROLL = (AppiumBy.XPATH, '//android.widget.ScrollView[@content-desc="test-Inventory item page"]')
    ADD = (AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART")
    BACK = (AppiumBy.ACCESSIBILITY_ID, "test-BACK TO PRODUCTS")

    def description_lines(self):
        block = self.find(self.DESCRIPTION)
        return [element.text for element in block.find_elements(*self.DESCRIPTION_LINES)]

    def price(self):
        return self.scroll_to(self.PRICE, self.SCROLL).text

    def add_to_cart(self):
        self.find(self.DESCRIPTION)
        self.scroll_to(self.ADD, self.SCROLL).click()
        self.find((AppiumBy.ACCESSIBILITY_ID, "test-REMOVE"))

    def back_to_products(self):
        self.click(self.BACK)

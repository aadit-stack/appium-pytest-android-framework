"""Cart contents and the cart icon shared across shopping screens."""
from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


class CartPage(BasePage):
    ICON = (AppiumBy.ACCESSIBILITY_ID, "test-Cart")
    BADGE = (AppiumBy.XPATH, '//*[@content-desc="test-Cart"]//android.widget.TextView')
    CONTENT = (AppiumBy.ACCESSIBILITY_ID, "test-Cart Content")
    ITEM = (AppiumBy.ACCESSIBILITY_ID, "test-Item")
    DESCRIPTION = (AppiumBy.ACCESSIBILITY_ID, "test-Description")
    TEXT = (AppiumBy.CLASS_NAME, "android.widget.TextView")
    PRICE_TEXT = (AppiumBy.XPATH, './/*[@content-desc="test-Price"]//android.widget.TextView')
    REMOVE = (AppiumBy.ACCESSIBILITY_ID, "test-REMOVE")
    CHECKOUT = (AppiumBy.ACCESSIBILITY_ID, "test-CHECKOUT")

    def open(self):
        self.click(self.ICON)
        self.find(self.CONTENT)

    def badge(self):
        return int(self.get_text(self.BADGE))

    def items(self):
        self.find(self.CONTENT)
        rows = self.driver.find_elements(*self.ITEM)
        return [
            (row.find_element(*self.DESCRIPTION).find_element(*self.TEXT).text,
             row.find_element(*self.PRICE_TEXT).text)
            for row in rows
        ]

    def remove(self):
        self.click(self.REMOVE)
        self.wait.until(lambda driver: not driver.find_elements(*self.ITEM))

    def checkout(self):
        if not self.driver.find_elements(*self.CHECKOUT):
            self.find((
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiScrollable(new UiSelector().description("test-Cart Content"))'
                '.scrollIntoView(new UiSelector().description("test-CHECKOUT"))',
            ))
        self.click(self.CHECKOUT)

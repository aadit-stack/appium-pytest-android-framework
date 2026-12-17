"""Product catalog and sorting controls."""
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CatalogPage(BasePage):
    PRODUCT_LIST = (AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS")
    ITEM_TITLE = (AppiumBy.ACCESSIBILITY_ID, "test-Item title")
    SORT_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-Modal Selector Button")
    SORT_OPTIONS = (AppiumBy.ACCESSIBILITY_ID, "Selector container")

    def is_loaded(self) -> bool:
        return self.is_displayed(self.PRODUCT_LIST, timeout=10)

    def sort_by(self, label):
        self.click(self.SORT_BUTTON)
        self.find(self.SORT_OPTIONS)
        self.click((AppiumBy.XPATH, f'//android.widget.TextView[@text="{label}"]'))
        self.wait.until(EC.invisibility_of_element_located(self.SORT_OPTIONS))
        self.find(self.ITEM_TITLE)

    def product_names(self):
        """Read titles in display order, counting overlapping viewports once."""
        self.find(self.ITEM_TITLE)
        names = []
        can_scroll = True
        while True:
            visible = [item.text for item in self.driver.find_elements(*self.ITEM_TITLE)]
            overlap = min(len(names), len(visible))
            while overlap and names[-overlap:] != visible[:overlap]:
                overlap -= 1
            names.extend(visible[overlap:])
            if not can_scroll:
                return names
            can_scroll = self.scroll_down(self.PRODUCT_LIST)

    def open_product(self, name):
        title = (AppiumBy.XPATH, f'//*[@content-desc="test-Item title" and @text="{name}"]')
        self.scroll_to(title, self.PRODUCT_LIST).click()

    def change_cart_item(self, name, action):
        """Tap ADD TO CART or REMOVE in the card for this product."""
        card = f'//*[@content-desc="test-Item" and .//*[@text="{name}"]]'
        button = (AppiumBy.XPATH, f'{card}//*[@content-desc="test-{action}"]')
        self.scroll_to(button, self.PRODUCT_LIST).click()

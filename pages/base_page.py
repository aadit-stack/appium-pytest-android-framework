"""Base page: shared waits and actions used by every page object."""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout: int = 15):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text: str):
        element = self.find(locator)
        element.clear()
        if text:
            element.send_keys(text)

    def get_text(self, locator) -> str:
        return self.find(locator).text

    def is_displayed(self, locator, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def hide_keyboard(self):
        """Close the on-screen keyboard if it is open."""
        if self.driver.is_keyboard_shown():
            self.driver.hide_keyboard()

    def scroll_down(self, container):
        """Scroll inside the list and return whether it can move farther."""
        return self.driver.execute_script(
            "mobile: scrollGesture",
            {"elementId": self.find(container).id, "direction": "down", "percent": 0.65},
        )

    def scroll_to(self, locator, container):
        """Find a visible control, scrolling its container down when needed."""
        can_scroll = True
        while True:
            for element in self.driver.find_elements(*locator):
                if element.is_displayed():
                    return element
            if not can_scroll:
                return self.find(locator)
            can_scroll = self.scroll_down(container)

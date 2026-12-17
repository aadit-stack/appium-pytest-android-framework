"""Navigation and state management from the side menu."""
import pytest

from pages.login_page import LoginPage
from pages.menu_page import MenuPage
from utils.data import load

pytestmark = [pytest.mark.menu, pytest.mark.regression]


@pytest.mark.smoke
def test_logout(driver, catalog):
    """TC-MENU-01: logout returns the user to the login form."""
    menu = MenuPage(driver)
    menu.open()
    menu.logout()
    assert LoginPage(driver).is_loaded()


def test_reset_app_state(driver, catalog, cart):
    """TC-MENU-02: resetting the app empties a previously populated cart."""
    catalog.change_cart_item(load("shopping")["name"], "ADD TO CART")
    assert cart.badge() == 1
    menu = MenuPage(driver)
    menu.open()
    menu.reset()
    cart.open()
    assert cart.items() == []


def test_all_items_from_cart(driver, catalog, cart):
    """TC-MENU-03: All Items on the cart screen opens the catalog."""
    cart.open()
    menu = MenuPage(driver)
    menu.open()
    menu.all_items()
    assert catalog.is_loaded()

"""Cart tests using a fresh standard-user session for each case."""
import pytest

from utils.data import load

pytestmark = [pytest.mark.cart, pytest.mark.regression]
PRODUCT = load("shopping")


@pytest.mark.smoke
def test_add_one_item(catalog, cart):
    """TC-CART-01: adding a product changes the cart badge to one."""
    catalog.change_cart_item(PRODUCT["name"], "ADD TO CART")
    assert cart.badge() == 1


@pytest.mark.smoke
def test_cart_item_name_and_price(catalog, cart):
    """TC-CART-02: the cart contains the selected product and price."""
    catalog.change_cart_item(PRODUCT["name"], "ADD TO CART")
    cart.open()
    assert cart.items() == [(PRODUCT["name"], PRODUCT["price"])]


def test_multiple_items(catalog, cart):
    """TC-CART-03: two different products produce a badge count of two."""
    catalog.change_cart_item(PRODUCT["name"], "ADD TO CART")
    catalog.change_cart_item(PRODUCT["second_name"], "ADD TO CART")
    assert cart.badge() == 2


def test_remove_from_cart(catalog, cart):
    """TC-CART-04: removing the only cart item leaves the cart empty."""
    catalog.change_cart_item(PRODUCT["name"], "ADD TO CART")
    cart.open()
    assert cart.items() == [(PRODUCT["name"], PRODUCT["price"])]
    cart.remove()
    assert cart.items() == []


def test_remove_from_catalog(catalog, cart):
    """TC-CART-05: removing a product on its card removes it from the cart."""
    catalog.change_cart_item(PRODUCT["name"], "ADD TO CART")
    assert cart.badge() == 1
    catalog.change_cart_item(PRODUCT["name"], "REMOVE")
    cart.open()
    assert cart.items() == []


def test_empty_cart(catalog, cart):
    """TC-CART-06: opening a fresh cart shows the cart screen with zero rows."""
    cart.open()
    assert cart.items() == []

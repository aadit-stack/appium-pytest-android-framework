"""Product details tests."""
import pytest

from pages.product_details_page import ProductDetailsPage
from utils.data import load

pytestmark = [pytest.mark.product_details, pytest.mark.regression]
PRODUCT = load("shopping")


@pytest.fixture
def details(driver, catalog):
    catalog.open_product(PRODUCT["name"])
    return ProductDetailsPage(driver)


def test_product_details_match_item(details):
    """TC-PDP-01: the selected product shows its name, description and price."""
    assert details.description_lines() == [PRODUCT["name"], PRODUCT["description"]]
    assert details.price() == PRODUCT["price"]


def test_add_from_details(details, cart):
    """TC-PDP-02: adding from details puts the selected item in the cart."""
    details.add_to_cart()
    cart.open()
    assert cart.items() == [(PRODUCT["name"], PRODUCT["price"])]


def test_back_to_products(details, catalog):
    """TC-PDP-03: Back to Products returns to the catalog."""
    details.back_to_products()
    assert catalog.is_loaded()

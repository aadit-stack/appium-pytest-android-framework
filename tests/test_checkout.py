"""Checkout tests."""
import pytest

from pages.checkout_complete_page import CheckoutCompletePage
from pages.checkout_info_page import CheckoutInfoPage
from pages.checkout_overview_page import CheckoutOverviewPage
from utils.data import load

pytestmark = [pytest.mark.checkout, pytest.mark.regression]
CHECKOUT = load("checkout")
PRODUCT = load("shopping")


@pytest.fixture
def info(driver, catalog, cart):
    catalog.change_cart_item(PRODUCT["name"], "ADD TO CART")
    cart.open()
    cart.checkout()
    return CheckoutInfoPage(driver)


@pytest.fixture
def overview(driver, info):
    info.submit(**CHECKOUT["address"])
    return CheckoutOverviewPage(driver)


@pytest.mark.smoke
def test_complete_checkout(driver, overview):
    """TC-CO-01: valid shipping information allows the user to finish an order."""
    overview.finish()
    assert CheckoutCompletePage(driver).is_loaded()


@pytest.mark.parametrize("case", CHECKOUT["validation"], ids=lambda case: case["id"])
def test_required_address_field(info, case):
    """TC-CO-02 through TC-CO-04: each missing field produces its exact error."""
    address = CHECKOUT["address"].copy()
    address[case["missing"]] = ""
    info.submit(**address)
    assert info.error_text() == case["message"]


def test_cancel_checkout(info, catalog, cart):
    """TC-CO-05: cancel from the info screen returns to the catalog with the cart intact."""
    info.cancel()
    assert catalog.is_loaded()
    cart.open()
    assert cart.items() == [(PRODUCT["name"], PRODUCT["price"])]


def test_item_total(overview):
    """TC-CO-06: the subtotal equals the selected product price before tax."""
    assert overview.subtotal_text() == f'Item total: {PRODUCT["price"]}'


@pytest.mark.smoke
def test_back_home_after_checkout(driver, overview, catalog):
    """TC-CO-07: the completion screen provides a route back to the catalog."""
    overview.finish()
    complete = CheckoutCompletePage(driver)
    assert complete.is_loaded()
    complete.back_home()
    assert catalog.is_loaded()

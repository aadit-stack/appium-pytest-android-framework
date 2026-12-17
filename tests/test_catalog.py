"""Catalog inventory and sorting tests."""
from decimal import Decimal

import pytest

from utils.data import load

pytestmark = [pytest.mark.catalog, pytest.mark.regression]
CATALOG = load("catalog")


@pytest.mark.smoke
def test_products_load(catalog):
    """TC-CAT-01: all expected products appear after login."""
    assert sorted(catalog.product_names()) == sorted(CATALOG["products"])


@pytest.mark.parametrize("option", CATALOG["sort_options"], ids=lambda option: option["id"])
def test_catalog_sort_order(catalog, option):
    """TC-CAT-02 through TC-CAT-05: sort the whole inventory by name or price."""
    catalog.sort_by(option["opposite"])
    catalog.sort_by(option["label"])
    names = catalog.product_names()
    products = CATALOG["products"]
    assert sorted(names) == sorted(products)
    values = names if option["field"] == "name" else [Decimal(products[name]) for name in names]
    assert values == sorted(values, reverse=option["descending"])

"""Login tests (8 cases: TC-LOGIN-01 to TC-LOGIN-08, see docs/test-cases.md)."""
import pytest

from pages.catalog_page import CatalogPage
from pages.login_page import LoginPage

pytestmark = [pytest.mark.regression, pytest.mark.login]

@pytest.mark.smoke
def test_valid_login_shows_catalog(driver, users):
    """TC-LOGIN-01: a valid user reaches the product catalog."""
    LoginPage(driver).login(**users["valid"])
    assert CatalogPage(driver).is_loaded()


@pytest.mark.smoke
def test_locked_out_user_sees_error(driver, users):
    """TC-LOGIN-02: a locked-out user cannot log in and sees an error."""
    login = LoginPage(driver)
    login.login(**users["locked_out"])
    assert login.error_text() == users["messages"]["locked_out"]


def assert_login_error(driver, username, password, expected):
    login = LoginPage(driver)
    login.login(username, password)
    assert login.error_text() == expected


def test_wrong_password(driver, users):
    """TC-LOGIN-03: a wrong password shows the no-match error."""
    assert_login_error(
        driver, users["valid"]["username"], users["invalid_password"],
        users["messages"]["no_match"],
    )


def test_wrong_username(driver, users):
    """TC-LOGIN-04: an unknown username shows the no-match error."""
    assert_login_error(
        driver, users["invalid_username"], users["valid"]["password"],
        users["messages"]["no_match"],
    )


def test_empty_username(driver, users):
    """TC-LOGIN-05: an empty username shows the required-field error."""
    assert_login_error(
        driver, "", users["valid"]["password"],
        users["messages"]["username_required"],
    )


def test_empty_password(driver, users):
    """TC-LOGIN-06: an empty password shows the required-field error."""
    assert_login_error(
        driver, users["valid"]["username"], "",
        users["messages"]["password_required"],
    )


def test_both_fields_empty(driver, users):
    """TC-LOGIN-07: username validation comes first when both fields are empty."""
    assert_login_error(
        driver, "", "",
        users["messages"]["username_required"],
    )


def test_problem_user_can_log_in(driver, users):
    """TC-LOGIN-08: problem_user can log in and reach the catalog."""
    LoginPage(driver).login(**users["problem"])
    assert CatalogPage(driver).is_loaded()

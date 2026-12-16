"""Login tests (8 cases: TC-LOGIN-01 to TC-LOGIN-08, see docs/test-cases.md)."""
import pytest

from pages.catalog_page import CatalogPage
from pages.login_page import LoginPage
from utils.data import load

pytestmark = [pytest.mark.regression, pytest.mark.login]

_MSG = load("users")["messages"]

# (case id, username, password, expected error message)
INVALID_LOGINS = [
    pytest.param("standard_user", "wrong_password", _MSG["no_match"], id="LOGIN-03-wrong-password"),
    pytest.param("invalid_user", "secret_sauce", _MSG["no_match"], id="LOGIN-04-wrong-username"),
    pytest.param("", "secret_sauce", _MSG["username_required"], id="LOGIN-05-empty-username"),
    pytest.param("standard_user", "", _MSG["password_required"], id="LOGIN-06-empty-password"),
    pytest.param("", "", _MSG["username_required"], id="LOGIN-07-both-empty"),
]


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
    assert users["messages"]["locked_out"] in login.error_text()


@pytest.mark.parametrize("username, password, expected_error", INVALID_LOGINS)
def test_invalid_login_shows_error(driver, username, password, expected_error):
    """TC-LOGIN-03 to TC-LOGIN-07: invalid or missing credentials show the right error."""
    login = LoginPage(driver)
    login.login(username, password)
    assert expected_error in login.error_text()


def test_problem_user_can_log_in(driver, users):
    """TC-LOGIN-08: problem_user can log in and reach the catalog."""
    LoginPage(driver).login(**users["problem"])
    assert CatalogPage(driver).is_loaded()

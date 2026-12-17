"""Shared fixtures and hooks for the Android test suite."""
import os
from pathlib import Path

import allure
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

from pages.cart_page import CartPage
from pages.catalog_page import CatalogPage
from pages.login_page import LoginPage
from utils.data import load

ROOT = Path(__file__).resolve().parent
APPIUM_URL = os.getenv("APPIUM_URL", "http://127.0.0.1:4723")
APP_PATH = os.getenv(
    "APP_PATH", str(ROOT / "apps" / "Android.SauceLabs.Mobile.Sample.app.2.7.1.apk")
)
DEVICE_NAME = os.getenv("DEVICE_NAME", "Android Emulator")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Store each phase's result on the test item so fixtures can see pass/fail."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture
def driver(request):
    """Start a fresh Appium session for each test and attach a screenshot on failure."""
    if not Path(APP_PATH).exists():
        pytest.fail(
            f"APK not found at {APP_PATH}. Download it (see README) or set APP_PATH.",
            pytrace=False,
        )

    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = DEVICE_NAME
    if serial := os.getenv("ANDROID_SERIAL"):
        options.udid = serial
    options.app = APP_PATH
    # The launcher splash forwards to MainActivity during a cold start.
    options.app_wait_activity = ".MainActivity"
    options.app_wait_duration = 90000
    options.set_capability("appium:uiautomator2ServerLaunchTimeout", 90000)
    options.set_capability("appium:newCommandTimeout", 120)
    options.set_capability("appium:autoGrantPermissions", True)

    session = webdriver.Remote(APPIUM_URL, options=options)
    try:
        yield session
        report = getattr(request.node, "rep_call", None)
        if report is not None and report.failed:
            allure.attach(
                session.get_screenshot_as_png(),
                name="screenshot_on_failure",
                attachment_type=allure.attachment_type.PNG,
            )
    finally:
        session.quit()


@pytest.fixture(scope="session")
def users():
    """Test accounts and expected messages from data/users.json."""
    return load("users")

@pytest.fixture
def catalog(driver, users):
    """Log in as the standard user for a shopping test."""
    LoginPage(driver).login(**users["valid"])
    page = CatalogPage(driver)
    page.find(page.PRODUCT_LIST)
    return page

@pytest.fixture
def cart(driver):
    return CartPage(driver)

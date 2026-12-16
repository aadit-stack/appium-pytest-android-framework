# Android Mobile Test Automation Framework

UI test automation for the **Sauce Labs sample Android app (Swag Labs)** using **Python, Appium, pytest** and the **Page Object Model**, with Allure reporting.

> **Status: work in progress.** The framework and the login tests are written. The remaining flows, CI and reporting are being added in small commits. See the roadmap below.

## Tech stack

- Python 3.10+
- Appium 4.1.0 with the UiAutomator2 10.8.6 driver
- pytest, Appium-Python-Client, allure-pytest
- Android Emulator (Android Studio)

## Test scope

32 planned test cases (8 smoke) across login, catalog, product details, cart, checkout and menu flows. The full list is in [docs/test-cases.md](docs/test-cases.md).

## Roadmap

- [x] Project structure, driver fixture, base page, screenshot on failure
- [x] Login tests (8 cases)
- [ ] Catalog and product details tests
- [ ] Cart tests
- [ ] Checkout tests
- [ ] Menu tests
- [ ] GitHub Actions workflow
- [ ] Exploratory testing charters and bug reports

## Project structure

```
.
├── pages/        Page objects (BasePage, LoginPage, CatalogPage, ...)
├── tests/        Test files, one per feature area
├── data/         Test data (users, expected messages)
├── utils/        Helpers (JSON data loader)
├── docs/         Test cases and test documentation
├── apps/         Put the APK here (not committed)
├── conftest.py   Appium driver fixture and failure screenshots
└── pytest.ini    Markers and default options
```

## Setup (Windows)

**Prerequisites:** Python 3.10+, JDK 17, Node.js (LTS), Android Studio with an emulator, `ANDROID_HOME` set.

1. Install Appium and the driver:
   ```
   npm install -g appium@4.1.0
   appium driver install uiautomator2@10.8.6
   ```
2. Download `Android.SauceLabs.Mobile.Sample.app.2.7.1.apk` from the [2.7.1 release](https://github.com/saucelabs/sample-app-mobile/releases) of `saucelabs/sample-app-mobile` and put it in the `apps/` folder.
3. Create a virtual environment and install dependencies:
   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

## Running the tests

1. Start the Android emulator, and check it shows up with `adb devices`.
2. In a separate terminal, start the Appium server: `appium`
3. Run the tests:
   ```
   pytest -m smoke            # smoke tests only
   pytest                     # full regression suite
   pytest tests/test_login.py # one file
   ```

Optional settings (environment variables): `APP_PATH`, `APPIUM_URL`, `DEVICE_NAME`.

## Reports

Results are written to `allure-results/`. To view the report, install the [Allure command-line tool](https://allurereport.org/docs/install/) and run:

```
allure serve allure-results
```

Screenshots are attached to failed tests automatically.

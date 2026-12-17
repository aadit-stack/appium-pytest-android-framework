# Test Cases

App under test: Sauce Labs sample Android app (Swag Labs) v2.7.1, run on an Android emulator.

**Status key:** `Passing` = the automated case passed on the emulator. `Coded` = automated, not yet verified against the app on the emulator. `Planned` = designed, not yet automated.
Tests are marked `Smoke` (also part of the full `Regression` suite) or `Regression` only.

| ID | Area | Scenario | Priority | Suite | Status |
|---|---|---|---|---|---|
| TC-LOGIN-01 | Login | Valid user logs in and sees the product catalog | High | Smoke | Passing |
| TC-LOGIN-02 | Login | Locked-out user sees a locked-out error | High | Smoke | Passing |
| TC-LOGIN-03 | Login | Wrong password shows a no-match error | High | Regression | Passing |
| TC-LOGIN-04 | Login | Wrong username shows a no-match error | High | Regression | Passing |
| TC-LOGIN-05 | Login | Empty username shows a "username required" error | Medium | Regression | Passing |
| TC-LOGIN-06 | Login | Empty password shows a "password required" error | Medium | Regression | Passing |
| TC-LOGIN-07 | Login | Both fields empty shows a "username required" error | Medium | Regression | Passing |
| TC-LOGIN-08 | Login | problem_user can log in and reach the catalog | Low | Regression | Passing |
| TC-CAT-01 | Catalog | Products load after login | High | Smoke | Passing |
| TC-CAT-02 | Catalog | Sort by name A to Z | Medium | Regression | Passing |
| TC-CAT-03 | Catalog | Sort by name Z to A | Medium | Regression | Passing |
| TC-CAT-04 | Catalog | Sort by price, low to high | Medium | Regression | Passing |
| TC-CAT-05 | Catalog | Sort by price, high to low | Medium | Regression | Passing |
| TC-PDP-01 | Product details | Details screen shows name, price and description | Medium | Regression | Passing |
| TC-PDP-02 | Product details | Add to cart from the details screen | Medium | Regression | Passing |
| TC-PDP-03 | Product details | Back navigation returns to the catalog | Low | Regression | Passing |
| TC-CART-01 | Cart | Add one item to the cart | High | Smoke | Passing |
| TC-CART-02 | Cart | Added item appears in the cart with the correct name and price | High | Smoke | Passing |
| TC-CART-03 | Cart | Add multiple items; cart badge shows the right count | Medium | Regression | Passing |
| TC-CART-04 | Cart | Remove an item from the cart screen | Medium | Regression | Passing |
| TC-CART-05 | Cart | Remove an item from the catalog screen | Medium | Regression | Passing |
| TC-CART-06 | Cart | Empty cart state is shown correctly | Low | Regression | Passing |
| TC-CO-01 | Checkout | Complete checkout with valid details (happy path) | High | Smoke | Passing |
| TC-CO-02 | Checkout | Missing first name shows a validation error | Medium | Regression | Passing |
| TC-CO-03 | Checkout | Missing last name shows a validation error | Medium | Regression | Passing |
| TC-CO-04 | Checkout | Missing postal code shows a validation error | Medium | Regression | Passing |
| TC-CO-05 | Checkout | Cancel from checkout returns to the catalog and preserves the cart | Low | Regression | Passing |
| TC-CO-06 | Checkout | Order overview shows the correct item total | Medium | Regression | Passing |
| TC-CO-07 | Checkout | Order complete screen is shown and Back Home returns to the catalog | High | Smoke | Passing |
| TC-MENU-01 | Menu | Logout returns to the login screen | High | Smoke | Passing |
| TC-MENU-02 | Menu | Reset App State empties the cart | Medium | Regression | Passing |
| TC-MENU-03 | Menu | Menu opens and navigates to the catalog | Low | Regression | Passing |

**Totals:** 32 test cases, 8 smoke.

TC-CO-05 follows the observed 2.7.1 behavior. The checkout form routes Cancel to the inventory list.

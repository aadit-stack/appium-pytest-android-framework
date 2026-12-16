# Android locator inventory

Observed on Swag Labs 2.7.1 (English), emulator-5554, Android API 37. Each screen below has a local XML hierarchy from Appium and a PNG screenshot in `allure-results/exploration/`. Both files use the capture name shown in each heading.

## login

| Element | Strategy | Locator | Notes |
|---|---|---|---|
| com.swaglabsmobileapp:id/action_bar_root | Resource ID | `com.swaglabsmobileapp:id/action_bar_root` |  |
| android:id/content | Resource ID | `android:id/content` |  |
| test-Login | Accessibility ID | `test-Login` |  |
| test-Username | Accessibility ID | `test-Username` |  |
| test-Password | Accessibility ID | `test-Password` |  |
| test-LOGIN | Accessibility ID | `test-LOGIN` |  |
| LOGIN | XPath | `//android.widget.TextView[@text="LOGIN"]` |  |
| test-standard_user | Accessibility ID | `test-standard_user` |  |
| test-locked_out_user | Accessibility ID | `test-locked_out_user` |  |
| test-problem_user | Accessibility ID | `test-problem_user` |  |
| android:id/navigationBarBackground | Resource ID | `android:id/navigationBarBackground` |  |

## catalog

| Element | Strategy | Locator | Notes |
|---|---|---|---|
| com.swaglabsmobileapp:id/action_bar_root | Resource ID | `com.swaglabsmobileapp:id/action_bar_root` |  |
| android:id/content | Resource ID | `android:id/content` |  |
| test-Menu | Accessibility ID | `test-Menu` |  |
| test-Cart | Accessibility ID | `test-Cart` |  |
| test-Cart drop zone | Accessibility ID | `test-Cart drop zone` |  |
| PRODUCTS | XPath | `//android.widget.TextView[@text="PRODUCTS"]` |  |
| test-Toggle | Accessibility ID | `test-Toggle` |  |
| test-Modal Selector Button | Accessibility ID | `test-Modal Selector Button` |  |
| test-PRODUCTS | Accessibility ID | `test-PRODUCTS` |  |
| test-Item | Accessibility ID | `test-Item` | Matches multiple nodes. Scope the lookup or specify the widget class. |
| test-Item title | Accessibility ID | `test-Item title` | Matches multiple nodes. Scope the lookup or specify the widget class. |
| test-Price | Accessibility ID | `test-Price` | Matches multiple nodes. Scope the lookup or specify the widget class. |
| test-Drag Handle | Accessibility ID | `test-Drag Handle` | Matches multiple nodes. Scope the lookup or specify the widget class. |
| test-ADD TO CART | Accessibility ID | `test-ADD TO CART` | Matches multiple nodes. Scope the lookup or specify the widget class. |
| ADD TO CART | XPath | `//android.widget.TextView[@text="ADD TO CART"]` |  |
| android:id/navigationBarBackground | Resource ID | `android:id/navigationBarBackground` |  |

## sorting

| Element | Strategy | Locator | Notes |
|---|---|---|---|
| android:id/content | Resource ID | `android:id/content` |  |
| Selector container | Accessibility ID | `Selector container` |  |
| Sort items by... | XPath | `//android.widget.TextView[@text="Sort items by..."]` |  |
| Name (A to Z) | XPath | `//android.widget.TextView[@text="Name (A to Z)"]` |  |
| Name (Z to A) | XPath | `//android.widget.TextView[@text="Name (Z to A)"]` |  |
| Price (low to high) | XPath | `//android.widget.TextView[@text="Price (low to high)"]` |  |
| Price (high to low) | XPath | `//android.widget.TextView[@text="Price (high to low)"]` |  |
| Cancel | XPath | `//android.widget.TextView[@text="Cancel"]` |  |
| android:id/navigationBarBackground | Resource ID | `android:id/navigationBarBackground` |  |

## details

| Element | Strategy | Locator | Notes |
|---|---|---|---|
| com.swaglabsmobileapp:id/action_bar_root | Resource ID | `com.swaglabsmobileapp:id/action_bar_root` |  |
| android:id/content | Resource ID | `android:id/content` |  |
| test-Menu | Accessibility ID | `test-Menu` |  |
| test-Cart | Accessibility ID | `test-Cart` |  |
| test-BACK TO PRODUCTS | Accessibility ID | `test-BACK TO PRODUCTS` |  |
| BACK TO PRODUCTS | XPath | `//android.widget.TextView[@text="BACK TO PRODUCTS"]` |  |
| test-Inventory item page | Accessibility ID | `test-Inventory item page` | Matches multiple nodes. Scope the lookup or specify the widget class. |
| test-Image Container | Accessibility ID | `test-Image Container` |  |
| test-Description | Accessibility ID | `test-Description` |  |
| test-Price | Accessibility ID | `test-Price` |  |
| test-REMOVE | Accessibility ID | `test-REMOVE` |  |
| REMOVE | XPath | `//android.widget.TextView[@text="REMOVE"]` |  |
| android:id/navigationBarBackground | Resource ID | `android:id/navigationBarBackground` |  |

## cart

| Element | Strategy | Locator | Notes |
|---|---|---|---|
| com.swaglabsmobileapp:id/action_bar_root | Resource ID | `com.swaglabsmobileapp:id/action_bar_root` |  |
| android:id/content | Resource ID | `android:id/content` |  |
| test-Menu | Accessibility ID | `test-Menu` |  |
| test-Cart | Accessibility ID | `test-Cart` |  |
| YOUR CART | XPath | `//android.widget.TextView[@text="YOUR CART"]` |  |
| QTY | XPath | `//android.widget.TextView[@text="QTY"]` |  |
| DESCRIPTION | XPath | `//android.widget.TextView[@text="DESCRIPTION"]` |  |
| test-Cart Content | Accessibility ID | `test-Cart Content` |  |
| test-Item | Accessibility ID | `test-Item` |  |
| test-Amount | Accessibility ID | `test-Amount` |  |
| test-Description | Accessibility ID | `test-Description` |  |
| test-Price | Accessibility ID | `test-Price` |  |
| test-REMOVE | Accessibility ID | `test-REMOVE` |  |
| REMOVE | XPath | `//android.widget.TextView[@text="REMOVE"]` |  |
| test-CONTINUE SHOPPING | Accessibility ID | `test-CONTINUE SHOPPING` |  |
| CONTINUE SHOPPING | XPath | `//android.widget.TextView[@text="CONTINUE SHOPPING"]` |  |
| test-CHECKOUT | Accessibility ID | `test-CHECKOUT` |  |
| CHECKOUT | XPath | `//android.widget.TextView[@text="CHECKOUT"]` |  |
| android:id/navigationBarBackground | Resource ID | `android:id/navigationBarBackground` |  |

## checkout-info

| Element | Strategy | Locator | Notes |
|---|---|---|---|
| com.swaglabsmobileapp:id/action_bar_root | Resource ID | `com.swaglabsmobileapp:id/action_bar_root` |  |
| android:id/content | Resource ID | `android:id/content` |  |
| test-Menu | Accessibility ID | `test-Menu` |  |
| test-Cart | Accessibility ID | `test-Cart` |  |
| CHECKOUT: INFORMATION | XPath | `//android.widget.TextView[@text="CHECKOUT: INFORMATION"]` |  |
| test-Checkout: Your Info | Accessibility ID | `test-Checkout: Your Info` |  |
| test-First Name | Accessibility ID | `test-First Name` |  |
| test-Last Name | Accessibility ID | `test-Last Name` |  |
| test-Zip/Postal Code | Accessibility ID | `test-Zip/Postal Code` |  |
| test-CANCEL | Accessibility ID | `test-CANCEL` |  |
| CANCEL | XPath | `//android.widget.TextView[@text="CANCEL"]` |  |
| test-CONTINUE | Accessibility ID | `test-CONTINUE` |  |
| CONTINUE | XPath | `//android.widget.TextView[@text="CONTINUE"]` |  |
| android:id/navigationBarBackground | Resource ID | `android:id/navigationBarBackground` |  |

## checkout-overview

| Element | Strategy | Locator | Notes |
|---|---|---|---|
| com.swaglabsmobileapp:id/action_bar_root | Resource ID | `com.swaglabsmobileapp:id/action_bar_root` |  |
| android:id/content | Resource ID | `android:id/content` |  |
| test-Menu | Accessibility ID | `test-Menu` |  |
| test-Cart | Accessibility ID | `test-Cart` |  |
| CHECKOUT: OVERVIEW | XPath | `//android.widget.TextView[@text="CHECKOUT: OVERVIEW"]` |  |
| QTY | XPath | `//android.widget.TextView[@text="QTY"]` |  |
| DESCRIPTION | XPath | `//android.widget.TextView[@text="DESCRIPTION"]` |  |
| test-CHECKOUT: OVERVIEW | Accessibility ID | `test-CHECKOUT: OVERVIEW` |  |
| test-Item | Accessibility ID | `test-Item` |  |
| test-Amount | Accessibility ID | `test-Amount` |  |
| test-Description | Accessibility ID | `test-Description` |  |
| test-Price | Accessibility ID | `test-Price` |  |
| FREE PONY EXPRESS DELIVERY! | XPath | `//android.widget.TextView[@text="FREE PONY EXPRESS DELIVERY!"]` |  |
| Item total: $29.99 | XPath | `//android.widget.TextView[@text="Item total: $29.99"]` |  |
| Tax: $2.40 | XPath | `//android.widget.TextView[@text="Tax: $2.40"]` |  |
| Total: $32.39 | XPath | `//android.widget.TextView[@text="Total: $32.39"]` |  |
| test-CANCEL | Accessibility ID | `test-CANCEL` |  |
| android:id/navigationBarBackground | Resource ID | `android:id/navigationBarBackground` |  |

## overview-bottom

| Element | Strategy | Locator | Notes |
|---|---|---|---|
| com.swaglabsmobileapp:id/action_bar_root | Resource ID | `com.swaglabsmobileapp:id/action_bar_root` |  |
| android:id/content | Resource ID | `android:id/content` |  |
| test-Menu | Accessibility ID | `test-Menu` |  |
| test-Cart | Accessibility ID | `test-Cart` |  |
| CHECKOUT: OVERVIEW | XPath | `//android.widget.TextView[@text="CHECKOUT: OVERVIEW"]` |  |
| QTY | XPath | `//android.widget.TextView[@text="QTY"]` |  |
| DESCRIPTION | XPath | `//android.widget.TextView[@text="DESCRIPTION"]` |  |
| test-CHECKOUT: OVERVIEW | Accessibility ID | `test-CHECKOUT: OVERVIEW` |  |
| Item total: $29.99 | XPath | `//android.widget.TextView[@text="Item total: $29.99"]` |  |
| Tax: $2.40 | XPath | `//android.widget.TextView[@text="Tax: $2.40"]` |  |
| Total: $32.39 | XPath | `//android.widget.TextView[@text="Total: $32.39"]` |  |
| test-CANCEL | Accessibility ID | `test-CANCEL` |  |
| CANCEL | XPath | `//android.widget.TextView[@text="CANCEL"]` |  |
| test-FINISH | Accessibility ID | `test-FINISH` |  |
| FINISH | XPath | `//android.widget.TextView[@text="FINISH"]` |  |
| android:id/navigationBarBackground | Resource ID | `android:id/navigationBarBackground` |  |

## checkout-complete

| Element | Strategy | Locator | Notes |
|---|---|---|---|
| com.swaglabsmobileapp:id/action_bar_root | Resource ID | `com.swaglabsmobileapp:id/action_bar_root` |  |
| android:id/content | Resource ID | `android:id/content` |  |
| test-Menu | Accessibility ID | `test-Menu` |  |
| test-Cart | Accessibility ID | `test-Cart` |  |
| CHECKOUT: COMPLETE! | XPath | `//android.widget.TextView[@text="CHECKOUT: COMPLETE!"]` |  |
| test-CHECKOUT: COMPLETE! | Accessibility ID | `test-CHECKOUT: COMPLETE!` |  |
| THANK YOU FOR YOU ORDER | XPath | `//android.widget.TextView[@text="THANK YOU FOR YOU ORDER"]` |  |
| test-BACK HOME | Accessibility ID | `test-BACK HOME` |  |
| BACK HOME | XPath | `//android.widget.TextView[@text="BACK HOME"]` |  |
| android:id/navigationBarBackground | Resource ID | `android:id/navigationBarBackground` |  |

## menu

| Element | Strategy | Locator | Notes |
|---|---|---|---|
| com.swaglabsmobileapp:id/action_bar_root | Resource ID | `com.swaglabsmobileapp:id/action_bar_root` |  |
| android:id/content | Resource ID | `android:id/content` |  |
| test-Close | Accessibility ID | `test-Close` |  |
| test-ALL ITEMS | Accessibility ID | `test-ALL ITEMS` |  |
| ALL ITEMS | XPath | `//android.widget.TextView[@text="ALL ITEMS"]` |  |
| test-WEBVIEW | Accessibility ID | `test-WEBVIEW` |  |
| WEBVIEW | XPath | `//android.widget.TextView[@text="WEBVIEW"]` |  |
| test-QR CODE SCANNER | Accessibility ID | `test-QR CODE SCANNER` |  |
| QR CODE SCANNER | XPath | `//android.widget.TextView[@text="QR CODE SCANNER"]` |  |
| test-GEO LOCATION | Accessibility ID | `test-GEO LOCATION` |  |
| GEO LOCATION | XPath | `//android.widget.TextView[@text="GEO LOCATION"]` |  |
| test-DRAWING | Accessibility ID | `test-DRAWING` |  |
| DRAWING | XPath | `//android.widget.TextView[@text="DRAWING"]` |  |
| test-ABOUT | Accessibility ID | `test-ABOUT` |  |
| ABOUT | XPath | `//android.widget.TextView[@text="ABOUT"]` |  |
| test-LOGOUT | Accessibility ID | `test-LOGOUT` |  |
| LOGOUT | XPath | `//android.widget.TextView[@text="LOGOUT"]` |  |
| test-RESET APP STATE | Accessibility ID | `test-RESET APP STATE` |  |
| RESET APP STATE | XPath | `//android.widget.TextView[@text="RESET APP STATE"]` |  |
| test-Menu | Accessibility ID | `test-Menu` |  |
| test-Cart | Accessibility ID | `test-Cart` |  |
| test-Cart drop zone | Accessibility ID | `test-Cart drop zone` |  |
| PRODUCTS | XPath | `//android.widget.TextView[@text="PRODUCTS"]` |  |
| test-Toggle | Accessibility ID | `test-Toggle` |  |
| test-Modal Selector Button | Accessibility ID | `test-Modal Selector Button` |  |
| test-PRODUCTS | Accessibility ID | `test-PRODUCTS` |  |
| test-Item | Accessibility ID | `test-Item` | Matches multiple nodes. Scope the lookup or specify the widget class. |
| test-Item title | Accessibility ID | `test-Item title` | Matches multiple nodes. Scope the lookup or specify the widget class. |
| test-Price | Accessibility ID | `test-Price` | Matches multiple nodes. Scope the lookup or specify the widget class. |
| test-Drag Handle | Accessibility ID | `test-Drag Handle` | Matches multiple nodes. Scope the lookup or specify the widget class. |
| test-ADD TO CART | Accessibility ID | `test-ADD TO CART` | Matches multiple nodes. Scope the lookup or specify the widget class. |
| ADD TO CART | XPath | `//android.widget.TextView[@text="ADD TO CART"]` |  |
| android:id/navigationBarBackground | Resource ID | `android:id/navigationBarBackground` |  |

## Validation messages

The error container has accessibility ID `test-Error message`. Read its child with `//*[@content-desc="test-Error message"]/android.widget.TextView` for the message text.

| Capture | Displayed text |
|---|---|
| both-empty | Username is required |
| username-required | Username is required |
| password-required | Password is required |
| wrong-password | Username and password do not match any user in this service. |
| wrong-user | Username and password do not match any user in this service. |
| locked | Sorry, this user has been locked out. |
| first-name | First Name is required |
| last-name | Last Name is required |
| postal-code | Postal Code is required |

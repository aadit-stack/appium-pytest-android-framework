# Exploratory sessions

Swag Labs 2.7.1, Medium_Phone_API_37.0, December 18, 2026. Durations below measure interaction after session setup. Raw notes, screenshots and UI hierarchies are in the local charters-20261218-184801 and charters-20261218-193400 result directories.

| Charter | Session times | Actions and observations | Coverage remaining |
|---|---|---|---|
| Rotation and display size | 15.1 s and 46.2 s | Requested landscape from the catalog. Appium timed out and Android continued reporting portrait. Applied a 900 x 1800 display override, captured the catalog, then restored the original size. | The capture after tapping a product still showed the catalog. Landscape layout and compact product details remain unverified. |
| Backgrounding and interruptions | 22.8 s and 17.3 s | Entered Ada on the checkout form, pressed Home, verified the launcher was foregrounded, and resumed the app. The form retained Ada. The notification-shade check did not confirm the shade was visible. Pixel Launcher showed an unresponsive-app dialog during the retry. | Notification-shade recovery remains unverified. |
| Fast taps and unusual form input | 16.4 s and 17.0 s | The first session encountered the notification shade during setup. The second captured a Pixel Launcher unresponsive-app dialog before the form was ready. | Rapid submissions, punctuation, long names and alphanumeric postal codes remain unverified. |

## Final follow-up on December 18

| Check | Result and evidence |
|---|---|
| Landscape layout | **Open.** Pixel Launcher displayed its unresponsive dialog on [attempt one](evidence/final-charters/landscape-attempt-1.png) and [the single retry](evidence/final-charters/landscape-attempt-2.png) (91.5 s and 43.3 s). Earlier the app stayed in portrait after a landscape request. The APK declares portrait orientation for MainActivity. No landscape layout was observed. |
| Compact product details | **Completed, 75.5 s.** At 900 x 1800, opened the Backpack, read its description and $29.99 price, then returned to the catalog. Restored the original display size. [Details screenshot](evidence/final-charters/compact-product.png) |
| Notification recovery | **Completed, 99.3 s.** Entered Ada on the checkout form, verified the [notification shade](evidence/final-charters/shade-visible.png) was visible, dismissed it and confirmed [the form retained Ada](evidence/final-charters/shade-recovered.png). |
| Rapid taps and unusual input | **Completed, 63.4 s.** Two consecutive Continue taps on the empty form produced [First Name is required](evidence/final-charters/rapid-validation.png). Submitted O'Neil-Smith, a 60-character surname and SW1A 1AA. Reached [order overview](evidence/final-charters/unusual-overview.png) with a $29.99 subtotal. |

These follow-up sessions yielded no new confirmed Swag Labs defect.

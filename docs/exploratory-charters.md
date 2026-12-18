# Exploratory sessions

Swag Labs 2.7.1, Medium_Phone_API_37.0, December 18, 2026. Durations below measure interaction after session setup. Raw notes, screenshots and UI hierarchies are in the local charters-20261218-184801 and charters-20261218-193400 result directories.

| Charter | Session times | Actions and observations | Coverage remaining |
|---|---|---|---|
| Rotation and display size | 15.1 s and 46.2 s | Requested landscape from the catalog. Appium timed out and Android continued reporting portrait. Applied a 900 x 1800 display override, captured the catalog, then restored the original size. | The capture after tapping a product still showed the catalog. Landscape layout and compact product details remain unverified. |
| Backgrounding and interruptions | 22.8 s and 17.3 s | Entered Ada on the checkout form, pressed Home, verified the launcher was foregrounded, and resumed the app. The form retained Ada. The notification-shade check did not confirm the shade was visible. Pixel Launcher showed an unresponsive-app dialog during the retry. | Notification-shade recovery remains unverified. |
| Fast taps and unusual form input | 16.4 s and 17.0 s | The first session encountered the notification shade during setup. The second captured a Pixel Launcher unresponsive-app dialog before the form was ready. | Rapid submissions, punctuation, long names and alphanumeric postal codes remain unverified. |

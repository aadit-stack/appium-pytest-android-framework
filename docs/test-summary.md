# Test summary

On December 18, 2026, all 32 regression cases passed in three consecutive local runs of Swag Labs Android 2.7.1. The suite has 27 pytest functions, including parametrized cases, and 8 smoke cases.

| Run | Passed | Failed | Errors | Xfailed | Duration |
|---|---:|---:|---:|---:|---:|
| 1 | 32 | 0 | 0 | 0 | 1115.95 s |
| 2 | 32 | 0 | 0 | 0 | 1037.71 s |
| 3 | 32 | 0 | 0 | 0 | 997.44 s |

Local environment: Windows, Python 3.13.3, pytest 9.2.0, Appium 4.1.0, UiAutomator2 10.8.6, Medium_Phone_API_37.0 with 4 KB pages.

The first two GitHub runs stopped during smoke testing on the compact display. The third used the 1080 x 2400, 420 dpi configuration and passed smoke and full regression. Compact-screen checkout reliability remains open. [GitHub Actions run](https://github.com/aadit-stack/appium-pytest-android-framework/actions/runs/50287567547)

## Exploratory follow-up

Completed compact product details, notification recovery, and rapid checkout taps with unusual input. Landscape layout remains open after two attempts were blocked by Pixel Launcher. See the [session observations and screenshots](exploratory-charters.md#final-follow-up-on-december-18). The automated suite was not rerun for this follow-up.

# Autotest-santehopt (Selenium + PyTest + POM, Firefox)

> **Note about the target site**: the brief mentions an online store and provides Santehopt page flows.
> This project automates Santehopt catalog with complex filters in the first block:
>   HEIGHT_LABEL = "Высота"
    COUNTRY_LABEL = "Страна"
    HEIGHT_VALUE = "181 мм"
    COUNTRY_VALUE = "Россия"
> In the second block:
>   INSTALL_TYPE_LABEL = "Тип установки"
    INSTALL_TYPE_VALUE = "Подвесной"
    COLOR_LABEL = "Цвет"
    COLOR_VALUE = "Белый"

## Tech stack
- Python 3.10+
- Selenium 4 (Firefox/Gecko)
- PyTest (+ xdist for parallel runs)
- Page Object Model (POM)
- webdriver-manager (automatic geckodriver)
- OOP composition for page/fragment objects
- Rich assertions/verification of business rules

## Project layout
```text
autotest-santehopt/
│
├── pages/
│   ├── base_page.py
│   ├── cart_page.py
│   ├── catalog_page.py
│   ├── checkout_page.py
│   ├── home_page.py
│   ├── product_page.py
│   ├── second_product.py
│
├── tests/
│   ├── __init__.py.py
│   └── test_shopping_journey.py
│
├── conftest.py
├── requirements.txt
└── README.md
```

## How to run
1. Create and activate a virtualenv.
2. Install dependencies:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install pytest selenium geckodriver-autoinstaller
   ```
3. Run tests on Firefox:
   ```bash
   pytest -m e2e -s
   ```
   Headless mode is default; set `HEADLESS=false` in `.env` to see the browser.
   Add `-n auto` for parallel execution (if you later add more tests).

## Environment
Copy `.env.example` to `.env` and adjust as needed:
```ini
BASE_URL=https://santehopt-perm.ru
HEADLESS=true
PAGE_LOAD_TIMEOUT=60
EXPLICIT_WAIT_TIMEOUT=25
```

## Design & verification
- **POM**: Each page encapsulates locators + behaviors. Catalog filters are modeled as behaviors with resilient locators
  (avoid brittle absolute XPaths).
- **Business rules verified**:
  - URL reflects "/catalog/ventilyatsiya/" listing and applied filters.
  - In first block filters Height and Country (181 and Russia ) are applied and a purchasable country and height are chosen on PDP.
  - On second block filters Type LABEL and Color value (Подвесной and Белый)and a purchasable ензу  and сщдщк are chosen on PDP.
  - Cart counter increments; prices are consistent between PLP/PDP/cart.
  - Checkout initiation lands on the expected step (stops before payment, avoids making an order).
- **Stability**:
  - Uses explicit waits; resilient XPaths/CSS with text matching; retries for dynamic shelves; JS scrolling where needed.

## Notes & fallbacks
- E-commerce UIs change frequently. If a selector stops working, search by visible Russian text first,
  then attribute-driven CSS/XPath. Fallback locators are included for common variants.
- If checkout requires authentication in your region or A/B bucket, the test marks xfail at that step with a clear reason.
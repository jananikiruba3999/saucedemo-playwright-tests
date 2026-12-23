# Saucedemo UI Test Automation (Playwright + pytest)

Automated UI tests for [saucedemo.com](https://www.saucedemo.com), a demo e-commerce site. The suite covers login, cart and checkout. It uses Python, Playwright, pytest and the Page Object Model.

## What the tests cover

| Area | Test | Type |
|---|---|---|
| Login | Valid login lands on the products page | Smoke |
| Login | 4 invalid logins show the correct error (locked user, wrong password, empty username, empty password) — data from CSV | Regression |
| Login | A logged-in user can log out | Smoke |
| Cart | Adding an item updates the cart badge | Regression |
| Cart | The added item appears in the cart | Regression |
| Checkout | Full order from cart to "Thank you for your order!" | Smoke |
| Checkout | An empty first name shows "Error: First Name is required" | Regression |

**10 tests in total** (3 smoke, 7 regression).

## Tech stack

- **Python 3**
- **Playwright** for browser automation
- **pytest** as the test runner (fixtures, markers, parametrize)
- **pytest-html** for HTML reports
- **openpyxl** for reading Excel test data

## Project structure

```
├── pages/                  # Page Object Model: one class per page
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/                  # Test files, grouped by feature
│   ├── test_login.py
│   ├── test_cart.py
│   └── test_checkout.py
├── data/                   # Test data kept outside the code
│   ├── invalid_login.csv
│   └── invalid_login.xlsx
├── conftest.py             # Shared fixture: logged_in_page
├── read_test_data.py       # Reads test data from CSV and Excel
├── pytest.ini              # Markers (smoke, regression) and test path
└── requirements.txt        # Python packages
```

## Design choices

- **Page Object Model:** locators and actions live in page classes. When the UI changes, I update one page file instead of every test.
- **Fixture for the precondition:** `logged_in_page` in `conftest.py` logs in before a test. Cart and checkout tests don't repeat login steps.
- **Data-driven tests:** the invalid-login test runs once per row in `data/invalid_login.csv` with `@pytest.mark.parametrize`. To add a new case, add a row to the CSV. No code change is needed.
- **Markers:** `smoke` for quick build checks, `regression` for the full run.
- **Stable checks:** after moving to a new page, the test first checks the page heading, so it never reads the old page.
- **Portable paths:** test data paths are built from the file's own location with `pathlib`, so the suite runs from any folder or machine.

## How to run

**1. Copy the project to your computer**
```
git clone https://github.com/jananikiruba3999/saucedemo-playwright-tests.git
cd saucedemo-playwright-tests
```

**2. Install the packages and the browsers**
```
pip install -r requirements.txt
playwright install
```

**3. Run the tests** (from the project folder)
```
pytest                      # all tests
pytest -m smoke             # smoke tests only
pytest -m regression        # regression tests only
pytest --headed             # watch the browser
```

**4. Create an HTML report**
```
pytest --html=reports/report.html --self-contained-html
```
Then open `reports/report.html` in a browser.

# Selenium Web Automation

A Python and Selenium test suite for the [SauceDemo](https://www.saucedemo.com/) sample web application. The tests cover valid and invalid login attempts and adding a product to the shopping cart.

## Requirements

- Python 3.10 or later
- Google Chrome

## Setup

Create and activate a virtual environment, then install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run the tests

```powershell
python -m pytest
```

The test suite opens Chrome and interacts with the live SauceDemo site. Selenium Manager handles browser driver setup when needed.

## Latest test results

Run on Python 3.14.7 with pytest 9.2.0:

```text
3 passed in 21.35s
```

Command: `python -m pytest test_login.py test_cart.py`

## Project structure

- `login_page.py`, `products_page.py`, `cart_page.py` — page objects and UI interactions
- `test_login.py`, `test_cart.py` — login and cart tests
- `conftest.py` — shared WebDriver fixture
- `requirements.txt` — Python dependencies

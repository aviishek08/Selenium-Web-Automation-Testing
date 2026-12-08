# Selenium Web Automation Testing

A beginner-friendly web automation testing project built using **Python, Selenium WebDriver, and pytest**. This project automates key user workflows on the [SauceDemo](https://www.saucedemo.com/) e-commerce demo website.

## Project Overview

The project uses the **Page Object Model (POM)** design pattern to organize page elements and browser interactions separately from test cases.

It covers essential e-commerce workflows, including user login, product listing, sorting, shopping cart operations, and checkout.

The project also includes automatic failure screenshot capture and HTML test reporting.

## Technologies Used

- Python
- Selenium WebDriver
- pytest
- pytest-html
- Google Chrome

## Automated Test Coverage

| Module | Test Scenarios | Tests |
|---|---|---:|
| Browser | Verify browser opens successfully | 1 |
| Login | Valid login, invalid login, empty fields | 3 |
| Products | Page display, product listing, price sorting | 3 |
| Cart | Add and remove products | 2 |
| Checkout | Empty field validation, successful checkout | 2 |
| **Total** | | **11** |

## Project Structure

```text
selenium-automation-testing/
│
├── pages/
│   ├── __init__.py
│   ├── login_page.py
│   ├── products_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_browser.py
│   ├── test_login.py
│   ├── test_products.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── screenshots/
│   └── test-report.png
│
├── reports/
├── conftest.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/aviishek08/Selenium-Web-Automation-Testing.git
cd Selenium-Web-Automation-Testing
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the automated tests

```bash
pytest -v
```

## Running Individual Test Modules

You can also execute tests for specific application modules:

```bash
pytest tests/test_login.py -v
pytest tests/test_products.py -v
pytest tests/test_cart.py -v
pytest tests/test_checkout.py -v
```

## HTML Test Report

Generate a detailed HTML test report using:

```bash
pytest -v --html=reports/report.html --self-contained-html
```

Open `reports/report.html` in a browser to view the test results.

### Test Execution Results

All 11 automated test cases passed successfully.

![Selenium Test Report](screenshots/test-report.png)

## Automatic Failure Screenshots

The project includes automatic screenshot capture when an automated test fails.

- Screenshots are saved in the `screenshots/` directory.
- Each screenshot is named after the failed test.
- The screenshot functionality is configured in `conftest.py`.
- Screenshots help identify and investigate UI-related test failures.

## Browser Configuration

- Chrome browser
- Headless execution (runs without displaying the browser window)
- Selenium WebDriver
- Explicit waits for synchronization with web elements
- Handling stale element references

## Test Website

Website: https://www.saucedemo.com/

Demo credentials:

- Username: `standard_user`
- Password: `secret_sauce`

## Key Learning Outcomes

- Web UI automation using Selenium WebDriver
- Writing automated test cases with pytest
- Implementing the Page Object Model
- Locating and interacting with web elements
- Handling form validation and user workflows
- Using explicit waits and handling synchronization issues
- Handling stale element references
- Capturing screenshots when tests fail
- Generating HTML test reports
- Organizing a maintainable automation testing project

## Project Status

**Completed — 11 automated test cases passing.**

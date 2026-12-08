from pages.login_page import LoginPage

def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login("standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url


def test_invalid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login("wrong_user", "wrong_password")

    error_message = login_page.get_error_message()

    assert "Username and password do not match" in error_message


def test_empty_login_fields(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.click_login()

    error_message = login_page.get_error_message()

    assert "Username is required" in error_message

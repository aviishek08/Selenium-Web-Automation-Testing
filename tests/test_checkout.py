from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def start_checkout(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    products_page = ProductsPage(driver)
    products_page.add_backpack_to_cart()
    products_page.open_cart()

    cart_page = CartPage(driver)
    cart_page.click_checkout()


def test_checkout_empty_fields_validation(driver):
    start_checkout(driver)

    checkout_page = CheckoutPage(driver)
    checkout_page.click_continue()

    error_message = checkout_page.get_error_message()

    assert "First Name is required" in error_message


def test_successful_checkout(driver):
    start_checkout(driver)

    checkout_page = CheckoutPage(driver)

    checkout_page.enter_checkout_information(
        "Avishek",
        "Test",
        "44600"
    )

    checkout_page.click_continue()
    checkout_page.finish_order()

    confirmation = checkout_page.get_confirmation_message()

    assert confirmation == "Thank you for your order!"

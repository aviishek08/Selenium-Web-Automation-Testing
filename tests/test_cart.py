from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage

def add_backpack_to_cart(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    products_page = ProductsPage(driver)
    products_page.add_backpack_to_cart()

    return products_page


def test_add_product_to_cart(driver):
    add_backpack_to_cart(driver)

    cart_badge = driver.find_element(
        "class name",
        "shopping_cart_badge"
    )

    assert cart_badge.text == "1"


def test_remove_product_from_cart(driver):
    products_page = add_backpack_to_cart(driver)
    products_page.open_cart()

    cart_page = CartPage(driver)
    cart_page.remove_backpack()

    assert cart_page.is_cart_empty()

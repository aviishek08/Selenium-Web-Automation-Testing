from pages.login_page import LoginPage
from pages.products_page import ProductsPage

def login_to_products(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")


def test_products_page_display(driver):
    login_to_products(driver)

    products_page = ProductsPage(driver)

    assert products_page.get_page_title() == "Products"


def test_product_listing(driver):
    login_to_products(driver)

    products_page = ProductsPage(driver)
    products = products_page.get_products()

    assert len(products) > 0

    for product in products:
        assert product.is_displayed()


def test_sort_products_by_price_low_to_high(driver):
    login_to_products(driver)

    products_page = ProductsPage(driver)
    products_page.sort_by_price_low_to_high()

    prices = products_page.get_prices()

    assert prices == sorted(prices)

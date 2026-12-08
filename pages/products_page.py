from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProductsPage:

    PRODUCTS_TITLE = (By.CLASS_NAME, "title")
    PRODUCT_ITEMS = (By.CLASS_NAME, "inventory_item")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    ADD_BACKPACK_BUTTON = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_page_title(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.PRODUCTS_TITLE)
        ).text

    def get_products(self):
        return self.wait.until(
            EC.presence_of_all_elements_located(self.PRODUCT_ITEMS)
        )

    def sort_by_price_low_to_high(self):
        dropdown = self.wait.until(
            EC.element_to_be_clickable(self.SORT_DROPDOWN)
        )

        Select(dropdown).select_by_value("lohi")

        self.wait.until(
            lambda driver: self.get_prices()
            == sorted(self.get_prices())
        )

    def get_prices(self):
        price_elements = self.driver.find_elements(
            *self.PRODUCT_PRICES
        )

        return [
            float(price.text.replace("$", ""))
            for price in price_elements
        ]

    def add_backpack_to_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self.ADD_BACKPACK_BUTTON)
        ).click()

    def open_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CART_LINK)
        ).click()

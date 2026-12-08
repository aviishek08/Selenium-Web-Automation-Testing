from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    REMOVE_BACKPACK_BUTTON = (By.ID, "remove-sauce-labs-backpack")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def remove_backpack(self):
        self.wait.until(
            EC.element_to_be_clickable(self.REMOVE_BACKPACK_BUTTON)
        ).click()

    def get_cart_items(self):
        return self.driver.find_elements(*self.CART_ITEMS)

    def is_cart_empty(self):
        self.wait.until(
            EC.invisibility_of_element_located(self.CART_ITEMS)
        )

        return len(self.get_cart_items()) == 0

    def click_checkout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        ).click()

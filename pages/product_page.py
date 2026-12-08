from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductPage(BasePage):

    PRODUCT = (By.ID, "product")
    PRODUCT_TITLE = (By.CSS_SELECTOR, "h1.h1")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".current-price")
    PRODUCT_IMAGE = (By.CSS_SELECTOR, ".product-cover img")
    QUANTITY = (By.ID, "quantity_wanted")
    ADD_TO_CART = (By.CSS_SELECTOR, ".add-to-cart")

    CART_MODAL = (By.ID, "blockcart-modal")
    PROCEED_TO_CHECKOUT = (
        By.CSS_SELECTOR,
        "#blockcart-modal a.btn-primary"
    )

    def open_page(self, url):
        self.driver.get(url)

    def add_to_cart(self):
        button = self.wait_clickable(self.ADD_TO_CART)
        button.click()

        self.wait_visible(self.CART_MODAL)

    def open_cart(self):
        self.wait_clickable(
            self.PROCEED_TO_CHECKOUT
        ).click()

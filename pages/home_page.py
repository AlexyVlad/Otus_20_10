import random

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):

    HEADER = (By.ID, "header")
    SEARCH = (By.ID, "search_widget")
    USER_INFO = (By.ID, "_desktop_user_info")
    CART = (By.ID, "_desktop_cart")
    FOOTER = (By.ID, "footer")
    PRODUCTS = (By.CSS_SELECTOR, ".product-miniature")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".product-miniature .price")

    def open_page(self):
        self.open("/")

    def get_random_product(self):
        products = self.wait_all_visible(self.PRODUCTS)

        product = random.choice(products)

        link = product.find_element(
            By.CSS_SELECTOR,
            "a.product-thumbnail"
        )

        return {
            "name": product.find_element(
                By.CSS_SELECTOR,
                ".product-title a"
            ).text,
            "url": link.get_attribute("href")
        }


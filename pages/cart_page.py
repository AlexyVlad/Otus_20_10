from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):

    CART = (By.ID, "cart")
    CART_ITEMS = (
        By.CSS_SELECTOR,
        ".cart-item, .product-line-grid"
    )
    PRODUCT_NAMES = (
        By.CSS_SELECTOR,
        ".product-line-info a.label"
    )

    def open_page(self):
        self.open("/cart?action=show")

    def get_product_names(self):
        elements = self.wait_all_visible(self.PRODUCT_NAMES)

        return [
            element.text.strip()
            for element in elements
        ]

    def contains_product(self, product_name):
        names = self.get_product_names()

        return any(
            product_name.lower() in name.lower()
            for name in names
        )

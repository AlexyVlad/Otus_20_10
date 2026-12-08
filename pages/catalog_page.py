from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CatalogPage(BasePage):

    BREADCRUMB = (By.CSS_SELECTOR, ".breadcrumb")
    CONTENT = (By.ID, "content-wrapper")
    PRODUCT_LIST_HEADER = (By.ID, "js-product-list-header")
    PRODUCT_LIST = (By.ID, "js-product-list")
    PRODUCTS = (By.CSS_SELECTOR, ".product-miniature")
    SEARCH_FILTERS = (By.ID, "search_filters")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".product-miniature .price")

    def open_page(self):
        self.open("/9-art")

    def get_first_product_link(self):
        return self.wait_visible(
            (By.CSS_SELECTOR, ".product-miniature a.product-thumbnail")
        ).get_attribute("href")

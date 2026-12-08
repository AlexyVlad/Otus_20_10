from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class AdminProductsPage(BasePage):
    NEW_PRODUCT = (By.CSS_SELECTOR, "a[href*='/sell/catalog/products/new'], a.btn-primary")

    CREATE_PRODUCT_FRAME = (By.NAME, "modal-create-product-iframe")

    CLOSE_TOOLBAR = (By.CSS_SELECTOR, "a.hide-button[title='Close Toolbar']")

    ADD_PRODUCT = (By.ID, "create_product_create")

    PRODUCT_NAME = (By.ID, "product_header_name_1")

    PRODUCT_PRICE = (By.ID, "form_step1_price")

    SAVE_PRODUCT = (By.ID, "product_footer_save")

    PRODUCT_SEARCH = (By.ID, "product_name")

    PRODUCT_SEARCH_BTN = (By.NAME, "product[actions][search]")

    PRODUCT_ROWS = (By.CSS_SELECTOR, "#product_catalog_list table tbody tr")

    KEBAB_MENU_BUTTON = (
        By.CSS_SELECTOR,
        "a.btn.btn-link.dropdown-toggle.dropdown-toggle-dots.dropdown-toggle-split.no-rotate"
    )

    DELETE_BUTTON = (By.CSS_SELECTOR, ".btn.tooltip-link.js-submit-row-action.dropdown-item.grid-delete-row-link")

    CONSENT_TO_DELETION_BUTTON = (By.CSS_SELECTOR, ".btn.btn-danger.btn-lg.btn-confirm-submit")


    def close_toolbar(self):
        try:
            button = self.wait.until(
                EC.element_to_be_clickable(self.CLOSE_TOOLBAR)
            )
            button.click()
        except Exception:
            pass


    def open_page(self):
        self.wait_visible((By.ID, "header_logo"))
        catalog_menu = self.wait_clickable((By.CSS_SELECTOR, "#subtab-AdminCatalog > a"))
        catalog_menu.click()
        products_menu = self.wait_clickable((By.CSS_SELECTOR, "#subtab-AdminProducts > a"))
        products_menu.click()
        self.wait.until(EC.url_contains("/sell/catalog/products"))

    def add_product(self, name):
        self.wait_clickable(self.NEW_PRODUCT).click()
        self.close_toolbar()
        self.wait.until(EC.frame_to_be_available_and_switch_to_it(self.CREATE_PRODUCT_FRAME))
        self.wait_clickable(self.ADD_PRODUCT).click()
        self.driver.switch_to.default_content()
        self.wait_visible(self.PRODUCT_NAME).send_keys(name)
        self.wait_clickable(self.SAVE_PRODUCT).click()
        self.wait.until(lambda driver: name in driver.page_source)

    def find_product(self, name):
        search = self.wait_visible(self.PRODUCT_SEARCH)
        search.clear()
        search.send_keys(name)
        self.wait_clickable(self.PRODUCT_SEARCH_BTN).click()

        self.wait.until(
            EC.visibility_of_element_located((
                By.XPATH,
                f"//tr[.//td[contains(@class, 'column-name')]//a[normalize-space()='{name}']]"
            ))
        )

    def delete_product(self, name):
        self.find_product(name)
        self.wait_clickable(self.KEBAB_MENU_BUTTON).click()
        self.wait_clickable(self.DELETE_BUTTON).click()
        self.wait_clickable(self.CONSENT_TO_DELETION_BUTTON).click()

        self.wait.until(
            EC.invisibility_of_element_located((
                By.XPATH,
                f"//tr[.//td[contains(@class, 'column-name')]"
                f"//a[normalize-space()='{name}']]"
            ))
        )

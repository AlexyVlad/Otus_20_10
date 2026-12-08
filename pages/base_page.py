from abc import ABC, abstractmethod

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class BasePage(ABC):

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, 15)

    @abstractmethod
    def open_page(self):
        pass

    def open(self, path=""):
        self.driver.get(f"{self.base_url}/{path.lstrip('/')}")

    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_present(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_all_visible(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def is_visible(self, locator):
        return self.wait_visible(locator).is_displayed()

    def get_first_product_price(self, price_locator):
        return self.wait_visible(price_locator).text.strip()

    CURRENCY_TOGGLE = (By.CSS_SELECTOR, "#_desktop_currency_selector .expand-more")
    CURRENCY_OPTIONS = (By.CSS_SELECTOR, "#_desktop_currency_selector a.dropdown-item")

    def change_currency(self, price_locator):
        old_price_element = self.wait_visible(price_locator)
        old_price = old_price_element.text.strip()

        current_currency = "Euro" if "€" in old_price else "US Dollar"
        target_currency = "US Dollar" if current_currency == "Euro" else "Euro"

        self.wait_clickable(self.CURRENCY_TOGGLE).click()
        currencies = self.wait.until(
            EC.visibility_of_all_elements_located(self.CURRENCY_OPTIONS)
        )

        target_currency_element = next(
            (
                currency for currency in currencies
                if currency.get_attribute("title") == target_currency
            ),
            None
        )

        if target_currency_element is None:
            raise AssertionError(f"Валюта {target_currency} не найдена")

        target_currency_element.click()
        self.wait.until(EC.staleness_of(old_price_element))
        new_price = self.wait_visible(price_locator).text.strip()

        return old_price, new_price

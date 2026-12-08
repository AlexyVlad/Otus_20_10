from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegistrationPage(BasePage):

    CUSTOMER_FORM = (By.ID, "customer-form")
    FIRST_NAME = (By.ID, "field-firstname")
    LAST_NAME = (By.ID, "field-lastname")
    EMAIL = (By.ID, "field-email")
    PASSWORD = (By.ID, "field-password")
    SUBMIT = (By.CSS_SELECTOR, "#customer-form button[type='submit']")
    ACCOUNT_LINK = (By.CSS_SELECTOR, "#_desktop_user_info a")

    def open_page(self):
        self.open("/registration")

    def register(self, first_name, last_name, email, password):
        self.wait_visible(self.FIRST_NAME).send_keys(first_name)
        self.wait_visible(self.LAST_NAME).send_keys(last_name)
        self.wait_visible(self.EMAIL).send_keys(email)
        self.wait_visible(self.PASSWORD).send_keys(password)

        self.wait_clickable(self.SUBMIT).click()

    def is_registered(self):
        return self.wait_visible(self.ACCOUNT_LINK).is_displayed()

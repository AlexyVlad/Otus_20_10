from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class AdminLoginPage(BasePage):

    LOGIN_FORM = (By.ID, "login_form")
    EMAIL = (By.ID, "email")
    PASSWORD = (By.ID, "passwd")
    SUBMIT = (By.ID, "submit_login")
    FORGOT_PASSWORD = (By.ID, "forgot-password-link")

    DASHBOARD = (By.CSS_SELECTOR, "#main .page-title")
    EMPLOYEE_MENU = (By.ID, "employee_infos")
    LOGOUT = (By.CSS_SELECTOR, "a[href*='logout']")

    def open_page(self):
        self.open("/administration")

    def login(self, email, password):
        self.wait_visible(self.EMAIL).send_keys(email)
        self.wait_visible(self.PASSWORD).send_keys(password)
        self.wait_clickable(self.SUBMIT).click()

    def is_logged_in(self):
        return self.wait_visible(self.DASHBOARD).is_displayed()

    def logout(self):
        self.wait_clickable(self.EMPLOYEE_MENU).click()
        self.wait_clickable(self.LOGOUT).click()

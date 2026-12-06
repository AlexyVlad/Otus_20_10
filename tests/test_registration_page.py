from pages.registration_page import RegistrationPage


def test_registration_page(browser, base_url):
    page = RegistrationPage(browser, base_url)
    page.open_page()

    assert page.is_visible(page.CUSTOMER_FORM)
    assert page.is_visible(page.FIRST_NAME)
    assert page.is_visible(page.LAST_NAME)
    assert page.is_visible(page.EMAIL)
    assert page.is_visible(page.PASSWORD)
    assert page.is_visible(page.SUBMIT)

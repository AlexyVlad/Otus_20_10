from pages.admin_login_page import AdminLoginPage


def test_admin_login_page(browser, base_url):
    page = AdminLoginPage(browser, base_url)
    page.open_page()

    assert page.is_visible(page.LOGIN_FORM)
    assert page.is_visible(page.EMAIL)
    assert page.is_visible(page.PASSWORD)
    assert page.is_visible(page.SUBMIT)
    assert page.is_visible(page.FORGOT_PASSWORD)

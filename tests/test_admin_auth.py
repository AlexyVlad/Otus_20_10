from pages.admin_login_page import AdminLoginPage


def test_admin_login_logout(
    browser,
    base_url,
    admin_credentials
):
    page = AdminLoginPage(browser, base_url)
    page.open_page()

    page.login(
        admin_credentials["email"],
        admin_credentials["password"]
    )

    assert page.is_logged_in(), "Admin login failed"

    page.logout()
    page.wait_visible(page.LOGIN_FORM)

    assert page.is_visible(page.LOGIN_FORM)

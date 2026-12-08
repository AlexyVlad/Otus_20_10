import uuid
from pages.admin_login_page import AdminLoginPage
from pages.admin_products_page import AdminProductsPage


def test_delete_product(browser, base_url, admin_credentials):

    login_page = AdminLoginPage(browser, base_url)
    products_page = AdminProductsPage(browser, base_url)

    login_page.open_page()

    login_page.login(
        admin_credentials["email"],
        admin_credentials["password"]
    )

    assert login_page.is_logged_in()

    product_name = f"Delete Product {uuid.uuid4().hex[:8]}"
    products_page.open_page()
    products_page.add_product(name=product_name)
    products_page.open_page()
    products_page.delete_product(product_name)

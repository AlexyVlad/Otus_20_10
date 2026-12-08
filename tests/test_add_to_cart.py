from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


def test_add_random_product_to_cart(browser, base_url):
    home = HomePage(browser, base_url)
    home.open_page()

    product = home.get_random_product()

    assert product["name"], "Product name is empty"

    product_page = ProductPage(browser, base_url)
    product_page.open_page(product["url"])

    product_page.add_to_cart()
    product_page.open_cart()
    cart = CartPage(browser, base_url)

    assert cart.contains_product(
        product["name"]
    ), f"Product {product['name']} not found in cart"

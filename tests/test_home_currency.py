from pages.home_page import HomePage


def test_currency_change_on_home_page(browser, base_url):

    page = HomePage(browser, base_url)
    page.open_page()
    products = page.wait_all_visible(page.PRODUCTS)

    assert len(products) > 0

    old_price, new_price = page.change_currency(
        page.PRODUCT_PRICE
    )

    print(f"Old price: {old_price}")
    print(f"New price: {new_price}")

    assert old_price != new_price, (
        f"Price did not change: {old_price}"
    )

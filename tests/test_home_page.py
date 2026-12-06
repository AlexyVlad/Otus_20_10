from pages.home_page import HomePage


def test_home_page(browser, base_url):
    page = HomePage(browser, base_url)
    page.open_page()

    assert page.is_visible(page.HEADER)
    assert page.is_visible(page.SEARCH)
    assert page.is_visible(page.USER_INFO)
    assert page.is_visible(page.CART)
    assert page.is_visible(page.FOOTER)

    products = page.wait_all_visible(page.PRODUCTS)
    assert len(products) > 0

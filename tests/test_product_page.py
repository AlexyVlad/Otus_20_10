from pages.catalog_page import CatalogPage
from pages.product_page import ProductPage


def test_product_page(browser, base_url):
    catalog = CatalogPage(browser, base_url)
    catalog.open_page()

    product_url = catalog.get_first_product_link()

    page = ProductPage(browser, base_url)
    page.open_page(product_url)

    assert page.is_visible(page.PRODUCT)
    assert page.is_visible(page.PRODUCT_TITLE)
    assert page.is_visible(page.PRODUCT_PRICE)
    assert page.is_visible(page.PRODUCT_IMAGE)
    assert page.is_visible(page.QUANTITY)
    assert page.is_visible(page.ADD_TO_CART)

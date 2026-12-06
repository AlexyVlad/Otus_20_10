from pages.catalog_page import CatalogPage


def test_catalog_page(browser, base_url):
    page = CatalogPage(browser, base_url)
    page.open_page()

    assert page.is_visible(page.BREADCRUMB)
    assert page.is_visible(page.CONTENT)
    assert page.is_visible(page.PRODUCT_LIST_HEADER)
    assert page.is_visible(page.PRODUCT_LIST)
    assert page.is_visible(page.SEARCH_FILTERS)

    products = page.wait_all_visible(page.PRODUCTS)
    assert len(products) > 0

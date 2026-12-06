from pages.home_page import HomePage
from pages.catalog_page import CatalogPage


def test_currency_switch_on_homepage(browser, base_url):

    home_page = HomePage(browser, base_url)

    home_page.open_page()

    old_price, new_price = home_page.change_currency(
        home_page.PRODUCT_PRICE
    )

    assert old_price != new_price, (
        f"Цена не изменилась: {old_price}"
    )


def test_currency_switch_in_catalog(browser, base_url):

    catalog_page = CatalogPage(browser, base_url)

    catalog_page.open_page()

    old_price, new_price = catalog_page.change_currency(
        catalog_page.PRODUCT_PRICE
    )

    assert old_price != new_price, (
        f"Цена не изменилась: {old_price}"
    )

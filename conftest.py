import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "firefox", "edge"],
        help="Browser to use: chrome, firefox or edge"
    )

    parser.addoption(
        "--base-url",
        action="store",
        default="http://localhost:8081",
        help="Base URL of PrestaShop"
    )

    parser.addoption(
        "--admin-email",
        action="store",
        default="admin@example.com",
        help="PrestaShop administrator email"
    )

    parser.addoption(
        "--admin-password",
        action="store",
        default="",
        help="PrestaShop administrator password"
    )


@pytest.fixture(scope="session")
def base_url(request):
    return request.config.getoption("--base-url")


@pytest.fixture(scope="function")
def browser(request):
    browser_name = request.config.getoption("--browser")

    if browser_name == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        driver = webdriver.Chrome(options=options)

    elif browser_name == "firefox":
        options = webdriver.FirefoxOptions()
        driver = webdriver.Firefox(options=options)

    elif browser_name == "edge":
        options = webdriver.EdgeOptions()
        driver = webdriver.Edge(options=options)

    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    yield driver

    driver.quit()


@pytest.fixture(scope="session")
def admin_credentials(request):
    return {
        "email": request.config.getoption("--admin-email"),
        "password": (
            request.config.getoption("--admin-password")
            or "Admin123!"
        )
    }

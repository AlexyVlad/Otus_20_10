import uuid
from pages.registration_page import RegistrationPage


def test_user_registration(browser, base_url):

    registration_page = RegistrationPage(browser, base_url)

    email = f"test_{uuid.uuid4().hex[:10]}@example.com"

    registration_page.open_page()

    registration_page.register(
        first_name="Test",
        last_name="User",
        email=email,
        password="TestPassword123!"
    )

    assert registration_page.is_registered()

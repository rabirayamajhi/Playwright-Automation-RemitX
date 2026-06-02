from pages.login_page import LoginPage
from pages.customer_page import CustomerPage

from config.settings import (
    URL,
    USERNAME,
    PASSWORD,
    ACCESS_CODE
)


def test_add_customer(page):

    # Login
    login = LoginPage(page)

    login.open_application(URL)

    login.login(
        USERNAME,
        PASSWORD,
        ACCESS_CODE
    )

    login.assert_title_contains("RemitX - Inficare")

    print("✅ Login Successful")

    # Wait dashboard fully loaded
    page.wait_for_load_state("networkidle")

    # Add Customer
    customer = CustomerPage(page)

    customer.add_customer()

    print("✅ Customer Added Successfully")
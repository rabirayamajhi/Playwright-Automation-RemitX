from pages.login_page import LoginPage
from pages.send_transaction_page import SendTransactionPage

from config.settings import (
    URL,
    USERNAME,
    PASSWORD,
    ACCESS_CODE
)


def test_send_transaction(page):

    # Login

    login = LoginPage(page)

    login.open_application(URL)

    login.login(
        USERNAME,
        PASSWORD,
        ACCESS_CODE
    )

    login.assert_title_contains(
        "RemitX - Inficare"
    )

    print("Login Successful")

    # Send Transaction

    tx = SendTransactionPage(page)

    tx.send_transaction()

    print("Send Transaction Successful")
from pages.login_page import LoginPage
from pages.transaction_report_page import TransactionReportPage

from config.settings import (
    URL,
    USERNAME,
    PASSWORD,
    ACCESS_CODE
)


def test_transaction_report(page):

    login = LoginPage(page)

    login.open_application(URL)

    login.login(
        USERNAME,
        PASSWORD,
        ACCESS_CODE
    )

    report = TransactionReportPage(page)

    report.view_transaction_report()

    print("Transaction Report Opened Successfull")
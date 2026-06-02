from playwright.sync_api import expect
from pages.base_page import BasePage


class TransactionReportPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.tx_frame = page.frame_locator("#frame_0")

        # Menu
        self.reporting_menu = page.get_by_role(
            "link",
            name="Reporting"
        )

        self.transaction_report_menu = page.get_by_text(
            "Transaction Report"
        )

        # Date
        self.from_date = self.tx_frame.locator(
            'input[name="FilterModel.FromDate"]'
        )

        self.view_detail_btn = self.tx_frame.get_by_role(
            "button",
            name="View Detail"
        )

    def open_transaction_report(self):

        self.click(self.reporting_menu)

        self.click(self.transaction_report_menu)

        expect(
            self.tx_frame.get_by_role(
                "row",
                name="Date Type TXN Date From Date"
            )
        ).to_be_visible()

    def select_from_date(self):

        self.click(self.from_date)

        self.tx_frame.get_by_role(
            "columnheader",
            name="June"
        ).click()

        self.tx_frame.get_by_role(
            "columnheader",
            name="2026"
        ).click()

        self.tx_frame.get_by_text(
            "2025"
        ).click()

        self.tx_frame.get_by_text(
            "Jul"
        ).click()

        self.tx_frame.get_by_role(
            "cell",
            name="1"
        ).nth(3).click()

    def search_transaction(self):

        self.click(self.view_detail_btn)

        expect(
            self.tx_frame.get_by_role(
                "row",
                name="1 TG21849154 AASHISH GHAJU"
            )
        ).to_be_visible()

    def open_transaction(self):

        self.tx_frame.get_by_role(
            "link",
            name="TG21849154"
        ).click()

    def view_transaction_report(self):

        self.open_transaction_report()

        self.select_from_date()

        self.search_transaction()

        self.open_transaction()
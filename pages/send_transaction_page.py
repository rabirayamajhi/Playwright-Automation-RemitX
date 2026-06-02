from playwright.sync_api import expect
from pages.base_page import BasePage


class SendTransactionPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        # Frames
        self.menu_frame = page.frame_locator("#framed_0")
        self.tx_frame = page.frame_locator("#frame_0")

        # Menu
        self.send_transaction_btn = self.menu_frame.get_by_role(
            "button",
            name="Send Transaction Send Money"
        )

        # Customer
        self.customer_dropdown = self.tx_frame.locator(
            "#select2-searchby-container"
        )

        self.customer_name_option = self.tx_frame.get_by_role(
            "option",
            name="Customer Name"
        )

        self.customer_search = self.tx_frame.locator(
            "#searchvalue"
        )

        # Receiver
        self.send_receiver_btn = self.tx_frame.get_by_role(
            "button",
            name="Send To Selected Receiver"
        )

        # Transaction
        self.amount = self.tx_frame.locator("#amount")

        self.calculate_btn = self.tx_frame.get_by_role(
            "button",
            name="Calculate"
        )

        self.continue_btn = self.tx_frame.get_by_role(
            "button",
            name="Continue"
        )

    # =====================================
    # OPEN SEND TRANSACTION
    # =====================================

    def open_send_transaction(self):

        self.click(self.send_transaction_btn)

        expect(
            self.tx_frame.get_by_role(
                "combobox",
                name="Customer Name"
            )
        ).to_be_visible()

    # =====================================
    # CUSTOMER
    # =====================================

    def select_customer(self):

        self.click(self.customer_dropdown)

        self.click(self.customer_name_option)

        self.fill(self.customer_search, "aas")

        customer = self.tx_frame.get_by_role(
            "link"
        ).filter(
            has_text="AASHISH"
        ).first

        expect(customer).to_be_visible()

        self.click(customer)

    # =====================================
    # RECEIVER
    # =====================================

    def select_receiver(self):

        receiver = self.tx_frame.get_by_role(
            "row"
        ).filter(
            has_text="Cash Pickup"
        ).first

        expect(receiver).to_be_visible()

        receiver.locator("label").click()

        self.click(self.send_receiver_btn)

    # =====================================
    # TRANSACTION DETAILS
    # =====================================

    def transaction_details(self):

        expect(
            self.tx_frame.get_by_role(
                "combobox",
                name="Allowances"
            )
        ).to_be_visible()

        # Source Of Income

        self.tx_frame.get_by_role(
            "textbox",
            name="Allowances"
        ).click()

        self.tx_frame.get_by_role(
            "option",
            name="Allowances"
        ).click()

        # Occupation

        self.tx_frame.get_by_role(
            "textbox",
            name="Armed Forces"
        ).click()

        self.tx_frame.get_by_role(
            "option",
            name="Armed Forces"
        ).click()

        # Purpose Of Remittance

        self.tx_frame.get_by_role(
            "textbox",
            name="Select"
        ).click()

        self.tx_frame.get_by_role(
            "option",
            name="Accounting Services"
        ).click()

        # Branch

        self.tx_frame.locator(
            "#beneficiary_location_branch"
        ).fill("abc")

        # Amount

        self.fill(self.amount, "999")

        self.click(self.calculate_btn)

        self.click(self.continue_btn)

    # =====================================
    # KYC
    # =====================================

    def kyc_confirmation(self):

        expect(
            self.tx_frame.get_by_role(
                "heading",
                name="KYC Confirmation"
            )
        ).to_be_visible()

        self.tx_frame.get_by_role(
            "button",
            name="Continue"
        ).click()

    # =====================================
    # PAYMENT
    # =====================================

    def payment_details(self):

        expect(
            self.tx_frame.get_by_role(
                "row",
                name="Payment Mode Amount Date"
            )
        ).to_be_visible()

        self.tx_frame.get_by_role(
            "textbox",
            name="Select"
        ).click()

        self.tx_frame.get_by_role(
            "option",
            name="Agent XYZ"
        ).click()

        self.tx_frame.get_by_role(
            "button",
            name="Continue"
        ).click()

    # =====================================
    # SUMMARY
    # =====================================

    def transaction_summary(self):

        expect(
            self.tx_frame.get_by_role(
                "button",
                name="Proceed Transaction"
            )
        ).to_be_visible()

        self.tx_frame.get_by_role(
            "button",
            name="Proceed Transaction"
        ).click()

        expect(
            self.tx_frame.get_by_role(
                "heading",
                name="Total Amount MYR"
            )
        ).to_be_visible()

        self.tx_frame.get_by_role(
            "button",
            name="Confirm Send!"
        ).click()

    # =====================================
    # COMPLETE FLOW
    # =====================================

    def send_transaction(self):

        print("Opening Send Transaction")
        self.open_send_transaction()

        print("Selecting Customer")
        self.select_customer()

        print("Selecting Receiver")
        self.select_receiver()

        print("Entering Transaction Details")
        self.transaction_details()

        print("Completing KYC")
        self.kyc_confirmation()

        print("Completing Payment")
        self.payment_details()

        print("Confirming Transaction")
        self.transaction_summary()

        print("Transaction Completed")
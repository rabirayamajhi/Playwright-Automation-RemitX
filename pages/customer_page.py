# pages/customer_page.py

from pages.base_page import BasePage


class CustomerPage(BasePage):

    def __init__(self, page):

        super().__init__(page)

        # Frames
        self.menu_frame = page.frame_locator("#framed_0")
        self.customer_frame = page.frame_locator("#frame_0")

        # Menu
        self.add_customer_menu = self.menu_frame.get_by_role(
            "button",
            name="Customer New Add Customer"
        )

        # Customer Type
        self.individual_tab = self.customer_frame.locator(
         "#iRemitForm"
        ).get_by_text("Individual")

        self.new_btn = self.customer_frame.get_by_role(
         "button",
         name="New"
        )

        self.individual_btn = self.customer_frame.locator(
         "#myModal"
        ).get_by_role(
        "button",
         name="Individual"
        )
        # Customer Details
        self.first_name = self.customer_frame.locator(
            "#sender_first_name"
        )

        self.middle_name = self.customer_frame.locator(
            "#sender_middle_name"
        )

        self.last_name = self.customer_frame.locator(
            "#sender_last_name"
        )

        self.nationality_dropdown = self.customer_frame.locator(
            "b"
        ).first

        self.philippines_option = self.customer_frame.get_by_role(
            "option",
            name="PHILIPPINES"
        )

        self.gender = self.customer_frame.locator(
            "#sender_gender"
        )


        self.dob_field = self.customer_frame.locator(
            "#sender_date_of_birth"
        )

        self.calendar_header = self.customer_frame.get_by_role(
            "row",
            name="Su Mo Tu We Th Fr Sa"
        )

        self.month_header = self.customer_frame.get_by_role(
            "columnheader",
            name="May"
        )

        self.month_picker = self.customer_frame.get_by_role(
            "row",
            name="«"
        )

        self.month_option = self.customer_frame.get_by_text(
            "May",
            exact=True
        )

        self.date_14 = self.customer_frame.get_by_role(
            "cell",
            name="14"
        )


        self.email = self.customer_frame.locator(
            "#sender_emailId"
        )

        self.mobile = self.customer_frame.locator(
            "#sender_mobile"
        )

        self.language_dropdown = self.customer_frame.locator(
            ".select2-selection__arrow"
        ).nth(1)

        self.english_option = self.customer_frame.get_by_role(
            "option",
            name="English"
        )

        self.country_dropdown = self.customer_frame.get_by_role(
            "combobox",
            name="MALAYSIA"
        ).locator("b")

        self.malaysia_option = self.customer_frame.get_by_role(
            "option",
            name="MALAYSIA"
        )

        self.zip_code = self.customer_frame.locator(
            "#sender_zip_code"
        )

        self.state = self.customer_frame.locator(
            "#sender_state_option"
        )

        self.city = self.customer_frame.locator(
            "#sender_city"
        )

        self.town = self.customer_frame.get_by_role(
            "textbox",
            name="Town"
        )

        self.address = self.customer_frame.locator(
            "#sender_address"
        )

        self.save_btn = self.customer_frame.get_by_role(
            "button",
            name=" Save"
        )

        self.ok_btn = self.customer_frame.get_by_role(
            "button",
            name="OK"
        )

    def add_customer(self):

        # Open Add Customer
        self.click(self.add_customer_menu)

        # Customer Type
        self.click(self.individual_tab)
        self.click(self.new_btn)
        self.click(self.individual_btn)

        # Customer Details
        self.fill(self.first_name, "Rabi")
        self.fill(self.middle_name, "Bikram")
        self.fill(self.last_name, "Rayamajhi")

        # Nationality
        self.click(self.nationality_dropdown)
        self.click(self.philippines_option)

        # Gender
        self.gender.select_option("M")

        # DOB
        self.click(self.dob_field)
        self.calendar_header.wait_for(state="visible")

        self.click(self.month_header)
        self.month_picker.wait_for(state="visible")

        self.click(self.month_option)
        self.click(self.date_14)

        # Email & Mobile
        self.fill(self.email, "Rabi111@gmail.com")
        self.fill(self.mobile, "+60123456789")

        # Language
        self.click(self.language_dropdown)
        self.click(self.english_option)

        # Country
        self.click(self.country_dropdown)
        self.click(self.malaysia_option)

        # Address Details
        self.fill(self.zip_code, "11")
        self.state.select_option("KL")
        self.fill(self.city, "Kwalalampur")
        self.fill(self.town, "Malaysia")
        self.fill(self.address, "123-Abc")



        

        # Save
        self.click(self.save_btn)
        self.click(self.ok_btn)
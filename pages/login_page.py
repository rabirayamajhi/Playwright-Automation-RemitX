from pages.base_page import BasePage


class LoginPage(BasePage):

    def __init__(self, page):

        super().__init__(page)

        self.username = page.locator(
            "input[placeholder='Enter username']"
        )

        self.password = page.locator(
            "input[placeholder='Enter password']"
        )

        self.access_code = page.locator(
            "input[name='AccessCode']"
        )

        self.login_btn = page.locator(
            "button:has-text('Login')"
        )

        self.clear_device_btn = page.locator(
            "a:has-text('Clear Active Device')"
        )

    def open_application(self, url):

        self.page.goto(url)

    def login(self, username, password, access_code):

        # First Login
        self.fill(self.username, username)
        self.fill(self.password, password)
        self.fill(self.access_code, access_code)

        self.click(self.login_btn)

        self.wait(3000)

        # Handle Multiple Device Login
        self.handle_multiple_device_login(
            username,
            password,
            access_code
        )

    def handle_multiple_device_login(
        self,
        username,
        password,
        access_code
    ):

        try:

            if self.clear_device_btn.is_visible():

                self.click(self.clear_device_btn)

                self.wait(3000)

                # Login Again
                self.fill(self.username, username)
                self.fill(self.password, password)
                self.fill(self.access_code, access_code)

                self.click(self.login_btn)

                self.wait(5000)

        except Exception:
            pass
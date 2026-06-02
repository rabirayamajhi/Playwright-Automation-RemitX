class BasePage:

    def __init__(self, page):

        self.page = page

    def click(self, locator):

        locator.click(timeout=60000)

    def fill(self, locator, value):

        locator.fill(value, timeout=60000)

    def wait(self, milliseconds=2000):

        self.page.wait_for_timeout(milliseconds)

    def assert_title_contains(self, expected_title):

        actual_title = self.page.title()

        assert expected_title.lower() in actual_title.lower(), (
            f"Expected title '{expected_title}' "
            f"but got '{actual_title}'"
        )
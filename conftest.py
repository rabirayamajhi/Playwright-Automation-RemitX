import pytest

from playwright.sync_api import sync_playwright

from config.settings import (
    BROWSER,
    HEADLESS
)


# --------------------------------
# PLAYWRIGHT
# --------------------------------
@pytest.fixture(scope="session")
def playwright_instance():

    with sync_playwright() as p:
        yield p


# --------------------------------
# BROWSER
# --------------------------------
@pytest.fixture(scope="session")
def browser(playwright_instance):

    browser = getattr(
        playwright_instance,
        BROWSER
    ).launch(
        headless=HEADLESS,
        slow_mo=500
    )

    yield browser

    browser.close()


# --------------------------------
# PAGE
# --------------------------------
@pytest.fixture(scope="function")
def page(browser):

    page = browser.new_page()

    yield page

    page.close()
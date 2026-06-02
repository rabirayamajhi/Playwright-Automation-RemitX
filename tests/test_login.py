import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://remitx-master.iremit.com.my/Agent")
    expect(page.get_by_role("img", name="Company Image")).to_be_visible()

    page.get_by_text("Partner Portal UAT You").click()
    page.get_by_role("textbox", name="Enter username").click()
    page.get_by_role("textbox", name="Enter username").fill("rabi001")
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill("rabi@123")
    page.get_by_role("textbox", name="Password").dblclick()
    page.get_by_role("textbox", name="Password").fill("Rabi@123")
    page.get_by_role("textbox", name="Access Code").click()
    page.get_by_role("textbox", name="Access Code").fill("22")
    page.get_by_role("button", name=" Login").click()
    expect(page.get_by_role("heading", name="Mutliple Device Login")).to_be_visible()

    page.get_by_role("link", name=" Cancel").click()
    expect(page.get_by_role("img", name="Company Image")).to_be_visible()

    page.get_by_role("textbox", name="Enter username").click()
    page.get_by_role("textbox", name="Enter username").fill("rabi001")
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill("Rabi@123")
    page.get_by_role("textbox", name="Access Code").click()
    page.get_by_role("textbox", name="Access Code").fill("22")
    page.get_by_role("button", name=" Login").click()
    expect(page.get_by_role("link", name="Activate Now")).to_be_visible()

    page.get_by_role("button", name=" Toggle navigation").click()
    expect(page.get_by_role("heading", name="UAT")).to_be_visible()

    page.get_by_role("link", name=" Reporting ").click()
    page.get_by_text("Transaction Report").click()
    expect(page.locator("#frame_0").content_frame.get_by_role("row", name="Date Type TXN Date From Date")).to_be_visible()

    page.locator("#frame_0").content_frame.locator("i").nth(1).click()
    page.locator("#frame_0").content_frame.locator("i").nth(1).click()
    page.locator("#frame_0").content_frame.locator("input[name=\"FilterModel.FromDate\"]").click()
    expect(page.locator("#frame_0").content_frame.get_by_role("row", name="Su Mo Tu We Th Fr Sa")).to_be_visible()

    page.locator("#frame_0").content_frame.get_by_role("columnheader", name="June").click()
    expect(page.locator("#frame_0").content_frame.get_by_role("row", name="«")).to_be_visible()

    page.locator("#frame_0").content_frame.get_by_role("columnheader", name="2026").click()
    expect(page.locator("#frame_0").content_frame.get_by_role("row", name="« 2020-")).to_be_visible()

    page.locator("#frame_0").content_frame.get_by_text("2025").click()
    expect(page.locator("#frame_0").content_frame.get_by_role("row", name="«")).to_be_visible()

    page.locator("#frame_0").content_frame.get_by_text("2025").click()
    page.locator("#frame_0").content_frame.get_by_text("Jul").click()
    expect(page.locator("#frame_0").content_frame.get_by_role("row", name="Su Mo Tu We Th Fr Sa")).to_be_visible()

    page.locator("#frame_0").content_frame.get_by_role("cell", name="1").nth(3).click()
    expect(page.locator("#frame_0").content_frame.get_by_role("row", name="Date Type TXN Date From Date")).to_be_visible()

    page.locator("#frame_0").content_frame.get_by_role("button", name=" View Detail").click()
    expect(page.locator("#frame_0").content_frame.get_by_role("row", name="1 TG21849154 AASHISH GHAJU")).to_be_visible()

    page.locator("#frame_0").content_frame.get_by_role("link", name="TG21849154").click()

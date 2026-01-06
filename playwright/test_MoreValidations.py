
from tkinter import dialog

from playwright.async_api import Page
from playwright.sync_api import expect


def test_UIChecks(page: Page):

    #hide display and placeholder
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button", name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

    #AlertBoxes
    page.on("dialog", lambda dialog: dialog.accept())
    page.get_by_role("button", name="Confirm").click()

    # Frame Handling
    frame = page.frame_locator("#courses-iframe")
    # Wait for the iframe content to load fully
    frame.locator("a:has-text('All Access')").wait_for(state="visible", timeout=10000)
    # Click link
    frame.locator("a:has-text('All Access')").click()
    # Validate text inside the frame
    expect(frame.locator("body")).to_contain_text("Happy Subscribers")

def test_UIChecks1(page: Page):

    #Check the price of rice is equal to 37
    #identify the price column
    #identify rice row
    #extract the price of the rice
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count() > 0:
            priceColValue = index;
            print(f"price column value is {priceColValue}")
            break

    riceRow = page.locator("tr").filter(has_text="Rice")
    print(f"rice row value is {riceRow}")
    expect(riceRow.locator("td").nth(priceColValue)).to_have_text("37")

def test_UIChecks2(page: Page):

    #MouseHover
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.locator("#mousehover").hover()
    page.get_by_role("link", name="Top").click()
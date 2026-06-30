import pytest
from playwright.sync_api import sync_playwright, expect

from pages.login_page import LoginPage

def pytest_addoption(parser):
    parser.addoption("--browser-name", action="store", default="chromium")
    parser.addoption("--url", action="store", default="https://www.saucedemo.com")

@pytest.fixture
def sauce_page(request):
    browser_name = request.config.getoption("--browser-name")
    url = request.config.getoption("--url")

    playwright = sync_playwright().start()
    browser = getattr(playwright, browser_name).launch(headless=False)
    page = browser.new_page()
    page.goto(url)
    expect(page).to_have_title("Swag Labs")

    yield page

    browser.close()
    playwright.stop()

@pytest.fixture
def logged_in_page(sauce_page):
    login_page = LoginPage(sauce_page)
    login_page.login("standard_user", "secret_sauce")
    expect(sauce_page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(sauce_page.get_by_text("Swag Labs")).to_be_visible()
    expect(sauce_page.locator(".inventory_item").first).to_be_visible()
    return sauce_page


from pages.login_page import LoginPage
from pages.menu_page import MenuPage


def test_logout(logged_in_page):
    menu_page = MenuPage(logged_in_page)
    login_page = LoginPage(logged_in_page)

    menu_page.logout()
    login_page.expect_login_page()
    logged_in_page.goto("https://www.saucedemo.com/inventory.html")
    login_page.expect_login_page()

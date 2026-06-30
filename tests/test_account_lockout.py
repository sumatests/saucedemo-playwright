from pages.login_page import LoginPage


def test_account_lockout(sauce_page):
    login_page = LoginPage(sauce_page)

    login_page.login("locked_out_user", "secret_sauce")
    login_page.expect_locked_out_error()
    login_page.expect_login_page()

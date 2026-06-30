from playwright.sync_api import expect


class LoginPage:
    def __init__(self, page):
        self.page = page

    @property
    def username_input(self):
        return self.page.locator("#user-name")

    @property
    def password_input(self):
        return self.page.locator("#password")

    @property
    def login_button(self):
        return self.page.locator("#login-button")

    @property
    def locked_out_error(self):
        return self.page.get_by_text("Epic sadface: Sorry, this user has been locked out.")

    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def expect_login_page(self):
        expect(self.page).to_have_url("https://www.saucedemo.com/")
        expect(self.login_button).to_be_visible()

    def expect_locked_out_error(self):
        expect(self.locked_out_error).to_be_visible()

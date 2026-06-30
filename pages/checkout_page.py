from playwright.sync_api import expect


class CheckoutPage:
    def __init__(self, page):
        self.page = page

    @property
    def first_name_input(self):
        return self.page.locator("#first-name")

    @property
    def last_name_input(self):
        return self.page.locator("#last-name")

    @property
    def postal_code_input(self):
        return self.page.locator("#postal-code")

    @property
    def continue_button(self):
        return self.page.locator("#continue")

    def enter_checkout_details(self, first_name, last_name, postal_code):
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_zip_code(postal_code)
        self.click_continue()

    def enter_first_name(self, first_name):
        self.first_name_input.fill(first_name)

    def enter_last_name(self, last_name):
        self.last_name_input.fill(last_name)

    def enter_zip_code(self, zip_code):
        self.postal_code_input.fill(zip_code)

    def click_continue(self):
        self.continue_button.click()

    def expect_error_message(self, error_message):
        expect(self.page.locator("[data-test='error']")).to_have_text(error_message)


from playwright.sync_api import expect


class CheckoutCompletePage:
    def __init__(self, page):
        self.page = page

    @property
    def order_complete_message(self):
        return self.page.get_by_text("Thank you for your order!")

    @property
    def back_home_button(self):
        return self.page.locator("#back-to-products")

    @property
    def page_title(self):
        return self.page.locator(".title")

    def expect_order_complete_message(self):
        expect(self.order_complete_message).to_be_visible()

    def click_back_home(self):
        self.back_home_button.click()
        expect(self.page_title).to_have_text("Products")

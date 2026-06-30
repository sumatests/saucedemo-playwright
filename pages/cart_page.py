from playwright.sync_api import expect


class CartPage:
    def __init__(self, page):
        self.page = page

    @property
    def cart_badge(self):
        return self.page.locator(".shopping_cart_badge")

    @property
    def continue_shopping_button(self):
        return self.page.locator("#continue-shopping")

    @property
    def checkout_button(self):
        return self.page.locator("#checkout")

    def cart_item(self, product_name):
        return self.page.locator(".cart_item").filter(has_text=product_name)

    def expect_product_visible(self, product_name):
        expect(self.cart_item(product_name)).to_be_visible()

    def get_product_info(self, product_name):
        product = self.cart_item(product_name)
        expect(product).to_be_visible()
        description = product.locator(".inventory_item_desc").inner_text()
        price = product.locator(".inventory_item_price").inner_text()
        return description, price

    def get_cart_count(self):
        return self.cart_badge.inner_text()

    def expect_continue_shopping_visible(self):
        expect(self.continue_shopping_button).to_be_visible()

    def click_checkout(self):
        self.checkout_button.click()
        expect(self.page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")


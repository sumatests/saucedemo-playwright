from playwright.sync_api import expect


class CheckoutOverviewPage:
    def __init__(self, page):
        self.page = page

    @property
    def product_name(self):
        return self.page.locator(".inventory_item_name")

    @property
    def finish_button(self):
        return self.page.locator("#finish")

    @property
    def item_total(self):
        return self.page.locator(".summary_subtotal_label")

    @property
    def tax(self):
        return self.page.locator(".summary_tax_label")

    @property
    def total_price(self):
        return self.page.locator(".summary_total_label")

    def expect_product_visible(self, product_name):
        expect(self.product_name).to_have_text(product_name)

    def click_finish(self):
        self.finish_button.click()
        expect(self.page).to_have_url("https://www.saucedemo.com/checkout-complete.html")

    def expect_item_count(self):
        expect(self.item_total).to_contain_text("39.98")

    def expect_tax(self):
        expect(self.tax).to_contain_text("3.20")

    def expect_total_price(self):
        item_amount = float(self.item_total.inner_text().split("$")[1])
        tax_amount = float(self.tax.inner_text().split("$")[1])
        expected = round(item_amount + tax_amount, 2)
        expect(self.total_price).to_contain_text(str(expected))





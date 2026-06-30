from playwright.sync_api import expect


class InventoryPage:
    def __init__(self, page):
        self.page = page

    @property
    def product_card(self):
        return self.page.locator(".inventory_item")

    @property
    def product_image(self):
        return self.page.locator(".inventory_item img")

    @property
    def product_description(self):
        return self.page.locator(".inventory_item_description")

    @property
    def product_price(self):
        return self.page.locator(".inventory_item_price")

    @property
    def product_label(self):
        return self.page.locator(".inventory_item_label")

    @property
    def product_label_link(self):
        return self.page.locator(".inventory_item_label a")

    def expect_product_count(self):
        expect(self.product_card).to_have_count(6)

    def expect_all_products_have_images_desc_price_label(self):
        products = self.product_card.all()
        for product in products:
            expect(product.locator(".inventory_item_img img")).to_be_visible()
            expect(product.locator(".inventory_item_description")).to_be_visible()
            expect(product.locator(".inventory_item_price")).to_be_visible()
            expect(product.locator(".inventory_item_label")).to_be_visible()
            label_link = product.locator(".inventory_item_label a")
            expect(label_link).to_be_visible()
            expect(label_link).to_be_enabled()
            href = label_link.get_attribute("href")
            assert href is not None and href.strip() != ""

    def expect_all_products_have_description(self):
        products = self.product_card.all()
        for product in products:
            expect(product.locator(".inventory_item_img img")).to_be_visible()

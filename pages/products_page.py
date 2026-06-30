from playwright.sync_api import expect


class ProductsPage:
    def __init__(self, page):
        self.page = page

    @property
    def cart_badge(self):
        return self.page.locator(".shopping_cart_badge")

    @property
    def cart_link(self):
        return self.page.locator(".shopping_cart_link")

    @property
    def menu_bar(self):
        return self.page.locator("#react-burger-menu-btn")


    def product(self, product_name):
        return self.page.locator(".inventory_item").filter(has_text=product_name)

    def remove_button(self, product_id):
        return self.page.locator(f"#remove-{product_id}")

    def select_product(self, product_name):
        self.product(product_name).locator("button").click()

    def expect_remove_button_visible(self, product_id):
        expect(self.remove_button(product_id)).to_be_visible()

    def expect_cart_count(self, count):
        if count == 0:
            expect(self.cart_badge).not_to_be_visible()
        else:
            expect(self.cart_badge).to_have_text(str(count))

    def open_cart(self):
        self.cart_link.click()
        expect(self.page).to_have_url("https://www.saucedemo.com/cart.html")

    def click_remove_button(self, product_id):
        self.remove_button(product_id).click()

    def click_side_menu(self):
        self.menu_bar.click()



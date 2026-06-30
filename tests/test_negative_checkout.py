from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.products_page import ProductsPage


def test_negative_checkout(logged_in_page):
    product_name = "Sauce Labs Backpack"
    products_page = ProductsPage(logged_in_page)
    products_page.select_product("Sauce Labs Backpack")
    products_page.expect_remove_button_visible("sauce-labs-backpack")
    products_page.expect_cart_count(1)
    products_page.open_cart()
    cart_page = CartPage(logged_in_page)
    cart_page.click_checkout()
    checkout_page = CheckoutPage(logged_in_page)
    checkout_page.click_continue()
    checkout_page.enter_checkout_details("", "Doe", "12345")
    checkout_page.click_continue()
    checkout_page.expect_error_message("Error: First Name is required")

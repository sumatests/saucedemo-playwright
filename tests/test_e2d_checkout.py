from pages.cart_page import CartPage
from pages.checkout_complete_page import CheckoutCompletePage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.checkout_page import CheckoutPage
from pages.products_page import ProductsPage


def test_checkout(logged_in_page):
    product_name = "Sauce Labs Backpack"
    products_page = ProductsPage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    checkout_page = CheckoutPage(logged_in_page)
    overview_page = CheckoutOverviewPage(logged_in_page)
    complete_page = CheckoutCompletePage(logged_in_page)

    products_page.select_product(product_name)
    products_page.expect_remove_button_visible("sauce-labs-backpack")
    products_page.expect_cart_count(1)
    products_page.open_cart()
    cart_page.expect_product_visible(product_name)
    cart_page.click_checkout()
    checkout_page.enter_checkout_details("John", "Doe", "12345")
    overview_page.expect_product_visible(product_name)
    overview_page.click_finish()
    complete_page.expect_order_complete_message()
    complete_page.click_back_home()

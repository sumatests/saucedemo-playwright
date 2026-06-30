from pages import checkout_page, checkout_overview_page
from pages.cart_page import CartPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.checkout_page import CheckoutPage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_validate_item_total(logged_in_page):
        products_page = ProductsPage(logged_in_page)
        cart_page = CartPage(logged_in_page)
        checkout_page = CheckoutPage(logged_in_page)
        overview_page = CheckoutOverviewPage(logged_in_page)

        expected_products = {
            "Sauce Labs Backpack": {
                "description": "carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection.",
                "price": "$29.99",
            },
            "Sauce Labs Bike Light": {
                "description": "A red light isn't the desired state in testing but it sure helps when riding your bike at night. Water-resistant with 3 lighting modes, 1 AAA battery included.",
                "price": "$9.99",
            },
        }

        products_page.select_product("Sauce Labs Backpack")
        products_page.expect_remove_button_visible("sauce-labs-backpack")
        products_page.expect_cart_count(1)
        products_page.select_product("Sauce Labs Bike Light")
        products_page.expect_remove_button_visible("sauce-labs-bike-light")
        products_page.expect_cart_count(2)
        products_page.open_cart()

        cart_page.expect_product_visible("Sauce Labs Backpack")
        cart_page.expect_product_visible("Sauce Labs Bike Light")
        product_desc, product_price = cart_page.get_product_info("Sauce Labs Backpack")
        assert product_desc == expected_products["Sauce Labs Backpack"]["description"]
        assert product_price == expected_products["Sauce Labs Backpack"]["price"]
        product_desc, product_price = cart_page.get_product_info("Sauce Labs Bike Light")
        assert product_desc == expected_products["Sauce Labs Bike Light"]["description"]
        assert product_price == expected_products["Sauce Labs Bike Light"]["price"]
        assert cart_page.get_cart_count() == "2"
        cart_page.expect_continue_shopping_visible()
        cart_page.click_checkout()
        checkout_page.enter_checkout_details("John", "Doe", "12345")
        overview_page.expect_item_count()
        overview_page.expect_tax()
        overview_page.expect_total_price()



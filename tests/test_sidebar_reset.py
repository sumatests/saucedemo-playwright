from pages.cart_page import CartPage
from pages.menu_page import MenuPage
from pages.products_page import ProductsPage


def test_sidebar_reset(logged_in_page):
    products_page = ProductsPage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    expected_products = {
        "Sauce Labs Backpack": {
            "description": "carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection.",
            "price": "$29.99",
        },
        "Sauce Labs Bike Light": {
            "description": "A red light isn't the desired state in testing but it sure helps when riding your bike at night. Water-resistant with 3 lighting modes, 1 AAA battery included.",
            "price": "$9.99",
        },
        "Sauce Labs Bolt T-Shirt": {
            "description": "Get your testing superhero on with the Sauce Labs bolt T-shirt. From American Apparel, 100% ringspun combed cotton, heather gray with red bolt.",
            "price":"$15.99",
        }
    }

    products_page.select_product("Sauce Labs Backpack")
    products_page.expect_remove_button_visible("sauce-labs-backpack")
    products_page.expect_cart_count(1)
    products_page.select_product("Sauce Labs Bike Light")
    products_page.expect_remove_button_visible("sauce-labs-bike-light")
    products_page.expect_cart_count(2)
    products_page.select_product("Sauce Labs Bolt T-Shirt")
    products_page.expect_remove_button_visible("sauce-labs-bolt-t-shirt")
    products_page.expect_cart_count(3)
    products_page.click_side_menu()
    menu_page = MenuPage(logged_in_page)
    menu_page.click_app_reset_button()
    products_page.expect_cart_count(0)


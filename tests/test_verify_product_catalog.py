from pages.inventory_page import InventoryPage


def test_verify_product_catalog(logged_in_page):
    inventory = InventoryPage(logged_in_page)
    inventory.expect_product_count()
    inventory.expect_all_products_have_images_desc_price_label()

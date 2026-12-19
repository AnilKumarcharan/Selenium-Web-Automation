
from login_page import LoginPage
from products_page import ProductsPage
from cart_page import CartPage

def test_add_product_to_cart(driver):
    driver.get("https://www.saucedemo.com/")

    loginpage = LoginPage(driver)
    loginpage.login("standard_user", "secret_sauce")

    productspage = ProductsPage(driver)
    assert productspage.get_title() == "Products"

    productspage.add_backpack()
    assert productspage.get_cart_count() == "1"
    
    productspage.open_cart()

    cartpage = CartPage(driver)
    assert cartpage.get_item_name() == "Sauce Labs Backpack"
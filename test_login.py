
from login_page import LoginPage
from products_page import ProductsPage

def test_valid_login(driver):
    driver.get("https://www.saucedemo.com/")

    loginpage = LoginPage(driver)
    loginpage.login("standard_user", "secret_sauce")

    productspage = ProductsPage(driver)

    assert productspage.get_title() == "Products"


def test_invalid_login(driver):
    driver.get("https://www.saucedemo.com/")

    loginpage = LoginPage(driver)
    loginpage.login("wrong_user","wrong_password")

    error = loginpage.get_error_mssg()
    assert "Username and password do not match" in error


   






from selenium.webdriver.common.by import By
from base_page import BasePage

class ProductsPage(BasePage):

    PAGE_TITLE = (By.CLASS_NAME,"title")
    ADD_BACKPACK = (By.ID,"add-to-cart-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME,"shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME,"shopping_cart_link")

    def get_title(self):
        return self.get_text(self.PAGE_TITLE)

    def add_backpack(self):
        self.click(self.ADD_BACKPACK)

    def get_cart_count(self):
        return self.get_text(self.CART_BADGE)

    def open_cart(self):
        self.click(self.CART_LINK)     
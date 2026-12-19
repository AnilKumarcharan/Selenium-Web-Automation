
from selenium.webdriver.common.by import By
from base_page import BasePage

class CartPage(BasePage):

    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    def get_item_name(self):
        return self.get_text(self.ITEM_NAME)
    
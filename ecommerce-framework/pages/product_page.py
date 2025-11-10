# from selenium.webdriver.common.by import By
# from pages.base_page import BasePage


# class ProductPage(BasePage):
#     add_to_cart_btn = (By.XPATH, "//a[text()='Add to cart']")


#     def add_to_cart(self):
#         self.click(*self.add_to_cart_btn)

from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProductPage(BasePage):
    add_to_cart_btn = (By.XPATH, "//a[text()='Add to cart']")

    def add_to_cart(self):
        self.click(*self.add_to_cart_btn)

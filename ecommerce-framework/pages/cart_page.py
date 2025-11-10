from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    place_order_btn = (By.XPATH, "//button[text()='Place Order']")


    def proceed_to_checkout(self):
        self.click(*self.place_order_btn)
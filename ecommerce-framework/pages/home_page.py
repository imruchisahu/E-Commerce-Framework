# from selenium.webdriver.common.by import By
# from pages.base_page import BasePage


# class HomePage(BasePage):
#     product_link = (By.CSS_SELECTOR, 'a[href*="prod"]')
#     cart_link = (By.ID, 'cartur')


#     def open(self, url):
#         self.driver.get(url)


#     def open_first_product(self):
#         self.click(*self.product_link)


#     def go_to_cart(self):
#         self.click(*self.cart_link)


# from selenium.webdriver.common.by import By
# from pages.base_page import BasePage

# class HomePage(BasePage):
#     first_product = (By.CSS_SELECTOR, ".card h4 a")
#     cart_nav = (By.ID, "cartur")
#     login_nav = (By.ID, "login2")

#     def open_first_product(self):
#         self.click(*self.first_product)

#     def go_to_cart(self):
#         self.click(*self.cart_nav)

#     def open_login_modal(self):
#         self.click(*self.login_nav)






from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class HomePage(BasePage):
    first_product = (By.CSS_SELECTOR, ".card-title a")  # adjust if needed
    cart_link = (By.ID, "cartur")  # Demoblaze cart link

    def open_first_product(self):
        el = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.first_product)
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", el)
        el.click()

    # Add this method to go to cart
    def go_to_cart(self):
        el = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.cart_link)
        )
        el.click()

# from selenium.webdriver.common.by import By
# from pages.base_page import BasePage


# class LoginPage(BasePage):
#     username = (By.ID, 'loginusername')
#     password = (By.ID, 'loginpassword')
#     login_btn = (By.XPATH, "//button[text()='Log in']")


#     def open(self, url):
#         self.driver.get(url)


#     def login(self, username, password):
#     # demoblaze.com uses a modal; this is an example
#         self.type(*self.username, text=username)
#         self.type(*self.password, text=password)
#         self.click(*self.login_btn)

# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from pages.base_page import BasePage

# class LoginPage(BasePage):
#     username = (By.ID, 'loginusername')
#     password = (By.ID, 'loginpassword')
#     login_btn = (By.XPATH, "//button[text()='Log in']")

#     def open_login_modal(self):
#         # click the login link first
#         self.driver.find_element(By.ID, "login2").click()
#         WebDriverWait(self.driver, 10).until(
#             EC.visibility_of_element_located(self.username)
#         )

#     def login(self, username, password):
#         self.open_login_modal()  # ensure modal is open
#         self.type(*self.username, text=username)
#         self.type(*self.password, text=password)
#         self.click(*self.login_btn)


from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    username = (By.ID, "loginusername")
    password = (By.ID, "loginpassword")
    login_btn = (By.XPATH, "//button[text()='Log in']")

    def login(self, username, password):
        self.type(*self.username, text=username)
        self.type(*self.password, text=password)
        self.click(*self.login_btn)

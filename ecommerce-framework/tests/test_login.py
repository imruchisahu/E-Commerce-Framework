
# import pytest
# from pages.login_page import LoginPage


# @pytest.mark.smoke
# def test_login(driver, config):
#     lp = LoginPage(driver)
#     lp.open(config['base_url'])
#     # open site-specific login modal if needed
#     # example for demoblaze: click login nav item
#     # driver.find_element(By.ID, 'login2').click()
#     lp.login(config['user']['username'], config['user']['password'])
#     # verification depends on site; example: user welcome displayed
#     # assert 'Welcome' in driver.page_source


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


# import pytest
# from pages.login_page import LoginPage
# from pages.home_page import HomePage

# @pytest.mark.smoke
# def test_login(driver, config):
#     home = HomePage(driver)
#     home.open(config['base_url'])
#     home.open_login_modal()

#     lp = LoginPage(driver)
#     lp.login(config['user']['username'], config['user']['password'])

#     assert config['user']['username'] in driver.page_source


# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from pages.login_page import LoginPage

# def test_login(driver, config):
#     lp = LoginPage(driver)
#     lp.open(config['base_url'])
#     driver.find_element(By.ID, 'login2').click()  # open login modal
#     lp.login(config['user']['username'], config['user']['password'])

#     # wait for the welcome message
#     WebDriverWait(driver, 20).until(
#         EC.visibility_of_element_located((By.ID, 'nameofuser'))
#     )
#     welcome_text = driver.find_element(By.ID, 'nameofuser').text
#     assert config['user']['username'] in welcome_text

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
import json

# Load config
with open("testdata.json") as f:
    config_data = json.load(f)# TestUser1234

@pytest.mark.parametrize("user", config_data['users'])
def test_login(driver, user):
    lp = LoginPage(driver)
    lp.open(config_data['base_url'])

    # Open login modal
    driver.find_element(By.ID, 'login2').click()

    # Perform login
    lp.login(user['username'], user['password'])

    # Wait for the welcome message
    WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.ID, 'nameofuser'))
    )
    welcome_text = driver.find_element(By.ID, 'nameofuser').text

    # Assert user is logged in
    assert user['username'] in welcome_text

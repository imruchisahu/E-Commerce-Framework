# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC


# class BasePage:
#     def __init__(self, driver, timeout=10):
#         self.driver = driver
#         self.wait = WebDriverWait(driver, timeout)


#     def find(self, by, locator):
#         return self.wait.until(EC.presence_of_element_located((by, locator)))


#     def click(self, by, locator):
#         el = self.find(by, locator)
#         el.click()


#     def type(self, by, locator, text):
#         el = self.find(by, locator)
#         el.clear()
#         el.send_keys(text)


#     def is_displayed(self, by, locator):
#         try:
#             return self.find(by, locator).is_displayed()
#         except:
#             return False


from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def find(self, by, locator):
        return self.wait.until(EC.presence_of_element_located((by, locator)))

    def click(self, by, locator):
        el = self.wait.until(EC.element_to_be_clickable((by, locator)))
        el.click()

    def type(self, by, locator, text):
        el = self.wait.until(EC.visibility_of_element_located((by, locator)))
        el.clear()
        el.send_keys(text)

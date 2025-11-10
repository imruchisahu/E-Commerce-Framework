# from selenium.webdriver.common.by import By
# from pages.base_page import BasePage


# class CheckoutPage(BasePage):
#     name = (By.ID, 'name')
#     country = (By.ID, 'country')
#     city = (By.ID, 'city')
#     card = (By.ID, 'card')
#     month = (By.ID, 'month')
#     year = (By.ID, 'year')
#     purchase_btn = (By.XPATH, "//button[text()='Purchase']")


#     def fill_details_and_purchase(self, data):
#         self.type(*self.name, data.get('name'))
#         self.type(*self.country, data.get('country'))
#         self.type(*self.city, data.get('city'))
#         self.type(*self.card, data.get('card'))
#         self.type(*self.month, data.get('month'))
#         self.type(*self.year, data.get('year'))
#         self.click(*self.purchase_btn)


from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    name_input = (By.ID, "name")
    country_input = (By.ID, "country")
    city_input = (By.ID, "city")
    card_input = (By.ID, "card")
    month_input = (By.ID, "month")
    year_input = (By.ID, "year")
    purchase_btn = (By.XPATH, "//button[text()='Purchase']")

    def fill_details_and_purchase(self, order):
        self.type(*self.name_input, order['name'])
        self.type(*self.country_input, order['country'])
        self.type(*self.city_input, order['city'])
        self.type(*self.card_input, order['card'])
        self.type(*self.month_input, order['month'])
        self.type(*self.year_input, order['year'])
        self.click(*self.purchase_btn)

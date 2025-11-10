# import pytest
# import time
# from pages.home_page import HomePage
# from pages.product_page import ProductPage
# from pages.cart_page import CartPage
# from pages.checkout_page import CheckoutPage

# def test_e2e_shopping_flow(driver, config):
#     home = HomePage(driver)
#     home.open(config['base_url'])
#     # open first product
#     home.open_first_product()
#     product = ProductPage(driver)
#     product.add_to_cart()
# # demoblaze has an alert after adding - accept it
#     try:
#         alert = driver.switch_to.alert
#         alert.accept()
#     except Exception:
#         pass
#     home.go_to_cart()
#     cart = CartPage(driver)
#     cart.proceed_to_checkout()
    
#     checkout = CheckoutPage(driver)
#     checkout.fill_details_and_purchase(config['order'])

#     time.sleep(4)
#     assert 'Thank you' in driver.page_source or 'Purchase' in driver.page_source




# import pytest
# import time
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from pages.home_page import HomePage
# from pages.product_page import ProductPage
# from pages.cart_page import CartPage
# from pages.checkout_page import CheckoutPage

# def test_e2e_shopping_flow(driver, config):
#     wait = WebDriverWait(driver, 10)

#     # Open home page
#     home = HomePage(driver)
#     home.open(config['base_url'])

#     # Open first product
#     home.open_first_product()
#     product = ProductPage(driver)

#     # Wait for Add to Cart button to be clickable and click
#     add_btn = wait.until(EC.element_to_be_clickable(product.add_to_cart_btn))
#     add_btn.click()

#     # Handle alert
#     try:
#         alert = wait.until(EC.alert_is_present())
#         alert.accept()
#     except:
#         pass

#     # Go to cart
#     home.go_to_cart()
#     cart = CartPage(driver)

#     # Make sure cart page has checkout button
#     checkout_btn_locator = (By.XPATH, "//button[text()='Place Order']")  # adjust if needed
#     wait.until(EC.element_to_be_clickable(checkout_btn_locator)).click()

#     # Fill checkout details and purchase
#     checkout = CheckoutPage(driver)
#     checkout.fill_details_and_purchase(config['order'])

#     # Verification
#     time.sleep(3)
#     assert 'Thank you' in driver.page_source or 'Purchase' in driver.page_source



# import pytest
# import time
# from pages.home_page import HomePage
# from pages.product_page import ProductPage
# from pages.cart_page import CartPage
# from pages.checkout_page import CheckoutPage

# def test_e2e_shopping_flow(driver, config):
#     home = HomePage(driver)
#     home.open(config['base_url'])

#     home.open_first_product()
#     product = ProductPage(driver)
#     product.add_to_cart()

#     # Accept alert
#     try:
#         alert = driver.switch_to.alert
#         alert.accept()
#     except Exception:
#         pass

#     home.go_to_cart()
#     cart = CartPage(driver)
#     cart.proceed_to_checkout()

#     checkout = CheckoutPage(driver)
#     checkout.fill_details_and_purchase(config['order'])

#     time.sleep(2)
#     assert 'Thank you' in driver.page_source or 'Purchase' in driver.page_source



# import pytest
# from pages.home_page import HomePage
# from pages.product_page import ProductPage
# from pages.cart_page import CartPage
# from pages.checkout_page import CheckoutPage

# import json

# # Load test data
# with open("testdata.json") as f:
#     config_data = json.load(f)

# @pytest.mark.parametrize("user, order", zip(config_data['users'], config_data['orders']))
# def test_e2e_shopping_flow(driver, user, order, config_data):
#     home = HomePage(driver)
#     home.open(config_data['base_url'])

#     # open first product
#     home.open_first_product()
#     product = ProductPage(driver)
#     product.add_to_cart()

#     # handle alert
#     try:
#         alert = driver.switch_to.alert
#         alert.accept()
#     except Exception:
#         pass

#     home.go_to_cart()
#     cart = CartPage(driver)
#     cart.proceed_to_checkout()

#     checkout = CheckoutPage(driver)
#     checkout.fill_details_and_purchase(order)

#     # simple assertion
#     assert 'Thank you' in driver.page_source or 'Purchase' in driver.page_source


#muplitple inputs
import pytest
import json
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

# This will dynamically parametrize your test
def pytest_generate_tests(metafunc):
    if "user" in metafunc.fixturenames and "order" in metafunc.fixturenames:
        with open("testdata.json") as f:
            data = json.load(f)
        users = data['users']
        orders = data['orders']
        metafunc.parametrize("user,order", zip(users, orders))

def test_e2e_shopping_flow(driver, user, order):
    base_url = "https://www.demoblaze.com"

    home = HomePage(driver)
    home.open(base_url)

    # Open first product
    home.open_first_product()
    product = ProductPage(driver)
    product.add_to_cart()

    # Handle alert
    try:
        alert = driver.switch_to.alert
        alert.accept()
    except Exception:
        pass

    # Go to cart
    home.go_to_cart()
    cart = CartPage(driver)
    cart.proceed_to_checkout()

    # Checkout
    checkout = CheckoutPage(driver)
    checkout.fill_details_and_purchase(order)

    # Assertion
    assert 'Thank you' in driver.page_source or 'Purchase' in driver.page_source

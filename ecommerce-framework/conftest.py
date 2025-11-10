# import pytest
# import os
# import logging

# LOGGER = logging.getLogger(__name__)

# @pytest.hookimpl(hookwrapper=True)  # <- important
# def pytest_runtest_makereport(item, call):
#     # this hook runs for each phase (setup/call/teardown)
#     outcome = yield  # yield is now correct
#     rep = outcome.get_result()
    
#     if rep.when == 'call' and rep.failed:
#         driver = getattr(item, 'driver', None)
#         if driver:
#             screenshots_dir = os.path.join(os.getcwd(), 'screenshots')
#             os.makedirs(screenshots_dir, exist_ok=True)
#             file_path = os.path.join(screenshots_dir, f"{item.name}.png")
#             driver.save_screenshot(file_path)
#             LOGGER.error(f"Screenshot saved to {file_path}")



# import pytest
# import time
# import logging
# import os
# from utils.driver_factory import DriverFactory
# from utils.logger import setup_logger
# from utils.json_reader import read_json

# LOGGER = logging.getLogger(__name__)

# @pytest.fixture(scope='session')
# def config(request):
# #Reads simple config from testdata.json
#     data = read_json('testdata.json')
#     return data

# @pytest.fixture(scope='function')
# def driver(request, config):
#     browser = config.get('browser', 'chrome')
#     driver = DriverFactory.get_driver(browser)
#     driver.maximize_window()
# # attach driver to the node so hooks can access it
#     request.node.driver = driver
#     yield driver
#     #time.sleep(5)
#     driver.quit()

# def pytest_configure(config):
#     setup_logger()
# # Screenshot on failure and attach path
# def pytest_runtest_makereport(item, call):
#     # called when each test phase (setup/call/teardown) finishes
#     if call.when == 'call':
#         outcome = yield
#         rep = outcome.get_result()
#         if rep.failed:
#             driver = getattr(item, 'driver', None)
#             if driver:
#                 screenshots_dir = os.path.join(os.getcwd(), 'screenshots')
#                 os.makedirs(screenshots_dir, exist_ok=True)
#                 file_path = os.path.join(screenshots_dir, f"{item.name}.png")
#                 driver.save_screenshot(file_path)
#                 LOGGER.error(f"Screenshot saved to {file_path}")


# import pytest
# import os
# import logging
# from utils.driver_factory import DriverFactory
# from utils.json_reader import read_json

# LOGGER = logging.getLogger(__name__)

# @pytest.fixture(scope='session')
# def config():
#     """Read test configuration"""
#     return read_json('testdata.json')

# @pytest.fixture(scope='function')
# def driver(request, config):
#     browser = config.get('browser', 'chrome')
#     driver = DriverFactory.get_driver(browser)
#     driver.maximize_window()
#     request.node.driver = driver
#     yield driver
#     driver.quit()

# # --- Screenshot on failure ---
# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     # execute all other hooks to get the report object
#     outcome = yield
#     rep = outcome.get_result()

#     if rep.when == "call" and rep.failed:
#         driver = getattr(item, "driver", None)
#         if driver:
#             screenshots_dir = os.path.join(os.getcwd(), "screenshots")
#             os.makedirs(screenshots_dir, exist_ok=True)
#             file_path = os.path.join(screenshots_dir, f"{item.name}.png")
#             driver.save_screenshot(file_path)
#             LOGGER.error(f"Screenshot saved to {file_path}")


import pytest
import os
import logging
from selenium import webdriver
from utils.json_reader import read_json

LOGGER = logging.getLogger(__name__)

@pytest.fixture(scope='session')
def config():
    return read_json('testdata.json')



@pytest.fixture(scope='function')
def driver(request, config):
    browser = config.get('browser', 'chrome').lower()
    if browser == 'chrome':
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        driver = webdriver.Chrome(options=options)
    elif browser == 'firefox':
        driver = webdriver.Firefox()
    else:
        raise Exception(f"Browser {browser} not supported")
    
    request.node.driver = driver
    yield driver
    driver.quit()

     # --- Screenshot on failure ---
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # execute all other hooks to get the report object
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = getattr(item, "driver", None)
        if driver:
            screenshots_dir = os.path.join(os.getcwd(), "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)
            file_path = os.path.join(screenshots_dir, f"{item.name}.png")
            driver.save_screenshot(file_path)
            LOGGER.error(f"Screenshot saved to {file_path}")


import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions


@pytest.fixture()
def driver():
    options = FirefoxOptions()
    options.add_argument("--width=1400")
    options.add_argument("--height=1000")

    driver = webdriver.Firefox(options=options)
    driver.maximize_window()

    yield driver
    driver.quit()
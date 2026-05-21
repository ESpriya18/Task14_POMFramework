import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

from config.config_reader import read_config
from hooks.hook import *


@pytest.fixture(scope="function")
def setup():

    config = read_config("dev")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )

    driver.maximize_window()

    driver.get(config["url"])
    driver.implicitly_wait(5)

    yield driver

    driver.quit()
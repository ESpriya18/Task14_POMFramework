from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class WaitHelper:

    def __init__(self, driver):

        self.driver = driver

    def wait_for_visibility(self, locator, timeout=30):

        return WebDriverWait(
            self.driver,
            timeout
        ).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_presence(self, locator, timeout=30):

        return WebDriverWait(
            self.driver,
            timeout
        ).until(
            EC.presence_of_element_located(locator)
        )
    def wait_for_clickable(self, locator, timeout=10):

        return WebDriverWait(
            self.driver,
            timeout
        ).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_url_contains(self, text, timeout=30):

        return WebDriverWait(
        self.driver,
        timeout
    ).until(
        EC.url_contains(text)
    )


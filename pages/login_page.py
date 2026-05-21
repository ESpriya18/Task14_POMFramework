from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utilities.wait_helper import WaitHelper

class LoginPage(BasePage):

    username_input = (
        By.XPATH,
        "//input[contains(@placeholder,'mail')]"
    )

    password_input = (
        By.XPATH,
        "//input[@type='password']"
    )

    login_button = (
        By.XPATH,
        "//button[@type='submit']"
    )

    def __init__(self, driver):

        super().__init__(driver)

        self.wait_helper = WaitHelper(driver)

    def enter_username(self, username):

        self.wait_helper.wait_for_visibility(
            self.username_input
        ).send_keys(username)

    def enter_password(self, password):

        self.wait_helper.wait_for_visibility(
            self.password_input
        ).send_keys(password)

    def click_login(self):

        self.wait_helper.wait_for_visibility(
            self.login_button
        ).click()

    def login(self, username, password):

        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def is_username_displayed(self):

        element = self.wait_helper.wait_for_presence(
            self.username_input
        )

        return element.is_displayed()

    def is_password_displayed(self):

        element = self.wait_helper.wait_for_presence(
            self.password_input
        )

        return element.is_displayed()

    def is_login_button_enabled(self):

        element = self.wait_helper.wait_for_presence(
            self.login_button
        )

        return element.is_enabled()
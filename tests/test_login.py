import pytest
from pages.login_page import LoginPage
from config.config_reader import read_config

config = read_config("dev")

class TestLogin:

    def test_successful_login(self, setup):

        driver = setup

        login = LoginPage(driver)

        login.login(
            config["username"],
            config["password"]
        )

        assert "zenclass" in driver.current_url.lower()

    def test_unsuccessful_login(self, setup):

        driver = setup

        login = LoginPage(driver)

        login.login(
            "wrong@gmail.com",
            "wrongpassword"
        )

        assert "login" in driver.current_url.lower()

    def test_validate_username_input(self, setup):

        login = LoginPage(setup)

        assert login.is_username_displayed()
        print(setup.page_source)

    def test_validate_password_input(self, setup):

        login = LoginPage(setup)

        assert login.is_password_displayed()

    def test_validate_login_button(self, setup):

        login = LoginPage(setup)

        assert login.is_login_button_enabled()
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from config.config_reader import read_config

config = read_config("dev")

class TestLogout:

    def test_logout_functionality(self, setup):

        driver = setup

        login = LoginPage(driver)

        login.login(
            config["username"],
            config["password"]
        )

        dashboard = DashboardPage(driver)

        dashboard.logout()

        assert "login" in driver.current_url.lower()
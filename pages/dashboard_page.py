

from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utilities.wait_helper import WaitHelper

class DashboardPage(BasePage):

    profile_icon = (
        By.XPATH,
        "//div[contains(@class,'profile')]"
    )

    logout_button = (
        By.XPATH,
        "//*[contains(text(),'Log out')]"
    )
    popup_close_button = (
        By.XPATH,
        "//button[contains(@class,'close')]"
    )

    def __init__(self, driver):

        super().__init__(driver)

        self.wait_helper = WaitHelper(driver)

    def logout(self):

        self.close_popup_if_present()

        profile = self.wait_helper.wait_for_presence(
            self.profile_icon,
            timeout=40
        )

        self.driver.execute_script(
            "arguments[0].click();",
            profile
        )



        logout = self.wait_helper.wait_for_presence(
            self.logout_button,
            timeout=40
        )

        self.driver.execute_script(
            "arguments[0].click();",
            logout
        )
        self.wait_helper.wait_for_url_contains(
            "login",
            timeout=30
        )
    def close_popup_if_present(self):

            try:

                popup = self.wait_helper.wait_for_presence(
                    self.popup_close_button,
                    timeout=5
                )

                self.driver.execute_script(
                    "arguments[0].click();",
                    popup
                )

                print("Popup closed")

            except TimeoutException:

                print("No popup present")
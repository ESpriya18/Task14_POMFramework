from datetime import datetime

import pytest
import os

@pytest.hookimpl(hookwrapper=True)

def pytest_runtest_makereport(item, call):

    outcome = yield

    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs["setup"]

        os.makedirs("screenshots", exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        screenshot_path = (
            f"screenshots/{item.name}_{timestamp}.png"
        )

        driver.save_screenshot(screenshot_path)

        print(f"\nScreenshot saved: {screenshot_path}")
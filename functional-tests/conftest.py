import os
import pytest
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait


SCREENSHOT_DIR = Path(__file__).parent / "screenshots"

BASE_URL = os.getenv("BASE_URL", "http://frontend")
SELENIUM_URL = os.getenv("SELENIUM_URL", "http://localhost:4444")


@pytest.fixture
def browser(request):
    options = Options()
    options.add_argument("--window-size=1440,1000")

    driver = webdriver.Remote(
        command_executor=SELENIUM_URL,
        options=options
    )

    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 20)
    wait.until(
        lambda d: d.find_element("tag name", "h1").text
        == "DevOps Laptop Store"
    )

    # Start every test with an empty cart.
    driver.execute_async_script("""
        const done = arguments[0];
        fetch('/cart/api/cart/clear', { method: 'POST' })
          .then(() => done(true))
          .catch(() => done(false));
    """)

    yield driver

    # Save a screenshot if the test failed.
    report = getattr(request.node, "rep_call", None)

    if report and report.failed:
        SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
        filename = request.node.name + ".png"
        screenshot_path = SCREENSHOT_DIR / filename
        driver.save_screenshot(str(screenshot_path))
        print("Failure screenshot saved:", screenshot_path)

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)

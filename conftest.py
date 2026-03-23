import os
from datetime import datetime
import pytest
import allure
from selenium import webdriver
import pytest
from selenium import webdriver

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser to run tests on: chrome, firefox, edge")

@pytest.fixture
def setup(request):
    browser = request.config.getoption("--browser").lower()
    
    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--incognito")
        driver = webdriver.Chrome(options=options)
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument("-private")
        driver = webdriver.Firefox(options=options)
    elif browser == "edge":
        options = webdriver.EdgeOptions()
        options.add_argument("-inprivate")
        driver = webdriver.Edge(options=options)
    else:
        raise ValueError(f"Browser {browser} is not supported")

    driver.maximize_window()
    yield driver
    driver.quit()

SCREENSHOT_PATH = r"C:\Users\i-sriram.charagundla\OneDrive - Feuji Software Solutions Pvt Ltd\Desktop\Your_Shop\screenshots"

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)

    # Capture screenshot on setup or call failure
    if report.when in ("setup", "call") and report.failed:
        if 'setup' in item.fixturenames:
            try:
                driver = item.funcargs['setup']
                os.makedirs(SCREENSHOT_PATH, exist_ok=True)
                file_name = f'{item.nodeid.replace("/", "_").replace("::", "__")}_{datetime.now().strftime("%H-%M-%S")}.png'
                screenshot_binary = driver.get_screenshot_as_png()
                
                # Save to local directory
                with open(os.path.join(SCREENSHOT_PATH, file_name), "wb") as file:
                    file.write(screenshot_binary)
                
                # Attach to Allure Report
                allure.attach(
                    screenshot_binary,
                    name=f"Screenshot_{datetime.now().strftime('%H-%M-%S')}",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception as e:
                print(f"Failed to take screenshot: {e}")

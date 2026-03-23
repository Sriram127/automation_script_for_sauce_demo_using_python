import allure
from selenium.common.exceptions import WebDriverException, TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import logger

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Send keys '{data}' to element '{locator}'")
    def send_keys_to(self, locator, data=""):
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            element.clear()
            element.send_keys(data)
            logger.info(f"Entered text '{data}' into {locator}")
        except (WebDriverException, TimeoutException) as e:
            logger.error(f"Cannot send data to element {locator} - {str(e)}")
            raise AssertionError(f"Cannot send data to element {locator} - {str(e)}")

    @allure.step("Click on element '{locator}'")
    def click_on_element(self, locator):
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
            logger.info(f"Clicked on element {locator}")
        except (WebDriverException, TimeoutException) as e:
            logger.error(f"Cannot click on element {locator} - {str(e)}")
            raise AssertionError(f"Cannot click on element {locator} - {str(e)}")

    @allure.step("Check visibility of element '{locator}'")
    def is_visible(self, locator, description=""):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            logger.info(f"Element is visible: {description or locator}")
            return True
        except (WebDriverException, TimeoutException) as e:
            logger.warning(f"Element not visible: {description or locator}")
            return False

    @allure.step("Get element '{locator}'")
    def get_element(self, locator):
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            return element
        except (WebDriverException, TimeoutException) as e:
            logger.error(f"Cannot find element {locator} - {str(e)}")
            raise AssertionError(f"Cannot find element {locator} - {str(e)}")
            
    @allure.step("Get text of element '{locator}'")
    def get_text(self, locator):
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element.text
        except (WebDriverException, TimeoutException) as e:
            logger.error(f"Cannot get text from element {locator} - {str(e)}")
            raise AssertionError(f"Cannot get text from element {locator} - {str(e)}")

    @allure.step("Scroll to element '{locator}'")
    def scroll_to(self, locator):
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            self.driver.execute_script("arguments[0].scrollIntoView();", element)
            logger.info(f"Scrolled to element {locator}")
        except (WebDriverException, TimeoutException) as e:
            logger.error(f"Cannot scroll to element {locator} - {str(e)}")
            raise AssertionError(f"Cannot scroll to element {locator} - {str(e)}")

import allure
from selenium.webdriver.common.by import By
from BasePage.base_page import BasePage

class LoginPage(BasePage):
    username = (By.ID, 'user-name')
    password = (By.ID, 'password')
    lgn_btn = (By.ID, 'login-button')
    error_mess = (By.XPATH, "//h3[@data-test='error']")
    title = (By.XPATH, "//span[@data-test='title']")

    @allure.step("Login with username '{user}'")
    def login(self, user, pwd):
        self.send_keys_to(self.username, user)
        self.send_keys_to(self.password, pwd)
        self.click_on_element(self.lgn_btn)

    @allure.step("Get title text")
    def get_title_text(self):
        return self.get_text(self.title)

    @allure.step("Get error text")
    def get_error_text(self):
        return self.get_text(self.error_mess)
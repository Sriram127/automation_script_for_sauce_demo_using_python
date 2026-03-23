import allure
from selenium.webdriver.common.by import By
from BasePage.base_page import BasePage

class CartPage(BasePage):
    checkout_btn = (By.XPATH, "//button[text()='Checkout']")
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    continue_btn = (By.ID, "continue-shopping")

    @allure.step("Click on Cart Icon")
    def click_cart(self):
        self.click_on_element(self.cart_icon)
        
    @allure.step("Click on Continue Shopping")
    def continue_shopping(self):
        self.scroll_to(self.continue_btn)
        self.click_on_element(self.continue_btn)

    @allure.step("Click on Checkout")
    def checkout(self):
        self.click_on_element(self.checkout_btn)
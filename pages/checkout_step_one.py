import allure
from selenium.webdriver.common.by import By
from BasePage.base_page import BasePage

class CheckOut1(BasePage):
    frst_name = (By.ID, 'first-name')
    lst_name = (By.ID, 'last-name')
    zip_code = (By.ID, 'postal-code')
    ctn_btn = (By.ID, 'continue')
    fsh_btn = (By.NAME, 'finish')
    
    @allure.step("Confirm Order with first name '{firstname}', last name '{lastname}', zip code '{zipcode}'")
    def confirm_order(self, firstname, lastname, zipcode):
        self.send_keys_to(self.frst_name, firstname)
        self.send_keys_to(self.lst_name, lastname)
        self.send_keys_to(self.zip_code, zipcode)
        self.click_on_element(self.ctn_btn)
        self.click_on_element(self.fsh_btn)
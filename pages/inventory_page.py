import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from BasePage.base_page import BasePage

class InventoryPage(BasePage):
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    add_btn = (By.ID, "add-to-cart")
    sort_dropdown = (By.CLASS_NAME, "product_sort_container")

    @allure.step("Add product '{product}' to cart")
    def add_to_cart(self, product):
        product_path = (By.XPATH, f"//div[text()='{product}']")
        self.scroll_to(product_path)
        self.click_on_element(product_path)
        self.click_on_element(self.add_btn)

    @allure.step("Check if cart is visible")
    def is_cart_visible(self):
        return self.is_visible(self.cart_icon, "Cart Icon")

    @allure.step("Sort inventory by visible text '{visible_text}'")
    def sort_fun(self, visible_text):
        dropdown = self.get_element(self.sort_dropdown)
        select = Select(dropdown)
        select.select_by_visible_text(visible_text)

    @allure.step("Remove product '{product}' from cart")
    def remove_product(self, product):
        remove_btn = (By.XPATH, f"//div[normalize-space()='{product}']/parent::a/parent::div/div[@class='item_pricebar']/button")
        self.click_on_element(remove_btn)

    @allure.step("Get cart count")
    def get_cart_count(self):
        try:
            return int(self.get_text(self.cart_icon))
        except AssertionError:
            return 0  # element not found or empty
        except ValueError:
            return 0  # text is empty

import pytest
import allure

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_step_one import CheckOut1
from utils.json_reader import read_json

test_data = read_json("login.json")
login_data = read_json("common_data.json")

@allure.feature("Cart Functionality")
@allure.story("Add Item to Cart")
@allure.title("Test adding an item to the cart")
@pytest.mark.regression
def test_add_to_cart(setup):
    driver = setup
    driver.get(login_data["base_url"])
    login = LoginPage(driver)
    invent = InventoryPage(driver)
    
    login.login(login_data["username"], login_data["password"])
    assert login.get_title_text() == "Products", "The login failed for valid credentials"
    
    invent.add_to_cart("Sauce Labs Backpack")
    assert invent.get_cart_count() == 1, "the item was not added to the cart"
    assert invent.is_cart_visible(), "Cart is not visible"

@allure.feature("Login Functionality")
@allure.story("Multiple Logins")
@allure.title("Test valid and invalid login scenarios")
@pytest.mark.smoke
@pytest.mark.parametrize("user,pwd,result",
                         [("standard_user", "secret_sauce", "success"),
                          ("locked_out_user", "secret_sauce", "failed"),
                          ("", "secret_sauce", "failed"),
                          ("locked_out_user", "", "failed")
                          ])
def test_multiple_login(setup, user, pwd, result):
    driver = setup
    driver.get(login_data["base_url"])
    login = LoginPage(driver)
    login.login(user, pwd)
    
    if result == "success":
        assert login.get_title_text() == "Products", "The login failed for valid credentials"
    elif result == "failed":
        assert "Epic sadface" in login.get_error_text(), "The login worked for invalid credentials"

@allure.feature("Cart Functionality")
@allure.story("Remove Item from Cart")
@allure.title("Test removing an item from the cart")
def test_remove_flow(setup):
    driver = setup
    driver.get(login_data["base_url"])
    login = LoginPage(driver)
    invent = InventoryPage(driver)
    check = CartPage(driver)
    
    login.login(login_data["username"], login_data["password"])
    assert login.get_title_text() == "Products", "The login failed for valid credentials"
    
    invent.sort_fun("Name (Z to A)")
    invent.add_to_cart("Sauce Labs Backpack")
    assert invent.is_cart_visible(), "Cart is not visible"
    assert invent.get_cart_count() == 1, "the item was not added to the cart"
    
    check.click_cart()
    check.continue_shopping()
    
    invent.sort_fun("Name (A to Z)")
    invent.add_to_cart("Sauce Labs Bolt T-Shirt")
    assert invent.is_cart_visible(), "Cart is not visible"
    assert invent.get_cart_count() == 2, "the item was not added to the cart"
    
    check.click_cart()
    invent.remove_product("Sauce Labs Bolt T-Shirt")
    assert invent.get_cart_count() == 1, "the item was not removed from the cart"

@allure.feature("Checkout Functionality")
@allure.story("Successful Checkout Process")
@allure.title("Test end-to-end checkout flow")
def test_checkout(setup):
    driver = setup
    invent = InventoryPage(driver)
    check = CartPage(driver)
    login = LoginPage(driver)
    c = CheckOut1(driver)
    
    driver.get(login_data["base_url"])
    login.login(login_data["username"], login_data["password"])
    assert login.get_title_text() == "Products", "The login failed for valid credentials"
    
    invent.sort_fun("Name (Z to A)")
    invent.add_to_cart("Sauce Labs Backpack")
    assert invent.get_cart_count() == 1, "the item was not added to the cart"
    
    check.click_cart()
    check.checkout()
    c.confirm_order("Sriram", "Ch", "500058")
    assert "checkout-complete" in driver.current_url

@allure.feature("Login Functionality")
@allure.story("Data-Driven Testing")
@allure.title("Test login scenarios using JSON data")
@pytest.mark.parametrize("data", test_data)
def test_multiple_login_using_json(setup, data):
    driver = setup
    driver.get(login_data["base_url"])
    login = LoginPage(driver)
    
    login.login(data["username"], data["password"])
    if data["expected_result"] == "success":
        assert login.get_title_text() == "Products", "The login failed for valid credentials"
    elif data["expected_result"] == "failed":
        assert "Epic sadface" in login.get_error_text(), "The login worked for invalid credentials"

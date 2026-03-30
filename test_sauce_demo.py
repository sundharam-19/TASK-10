
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

# --- POSITIVE TEST CASES ---

def test_homepage_details(driver):
    """Verify Title and URL of the Homepage"""
    driver.get("https://www.saucedemo.com/")
    assert driver.title == "Swag Labs"
    assert "saucedemo.com" in driver.current_url

def test_positive_login(driver):
    """Verify Login and Dashboard URL with valid credentials"""
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Verify Dashboard URL
    assert driver.current_url == "https://saucedemo.com"

# --- NEGATIVE TEST CASES ---

def test_negative_login(driver):
    """Verify Login fails with incorrect credentials"""
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("locked_out_user")
    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.ID, "login-button").click()

    # Verify we are still on the login page and an error is shown
    error_message = driver.find_element(By.DATA_TEST, "error").text
    assert "Username and password do not match" in error_message
    assert driver.current_url == "https://www.saucedemo.com/"

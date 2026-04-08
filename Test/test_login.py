# test_login.py
"""
Production-ready Selenium Python tests generated from Cucumber BDD feature file for Login Functionality.
Includes:
- Readable, maintainable test code
- Validation and error handling
- Inline documentation for clarity
"""

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException, TimeoutException
import time

# Test data for login scenarios
VALID_USERNAME = "testuser"
VALID_PASSWORD = "password123"
INVALID_PASSWORD = "wrongpass"
LOGIN_URL = "http://example.com/login"  # Replace with actual login URL

@pytest.fixture(scope="module")
def driver():
    """Setup and teardown for WebDriver."""
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

def login(driver, username, password):
    """Reusable login action."""
    driver.get(LOGIN_URL)
    user_field = driver.find_element(By.ID, "username")
    pass_field = driver.find_element(By.ID, "password")
    user_field.clear()
    user_field.send_keys(username)
    pass_field.clear()
    pass_field.send_keys(password)
    login_btn = driver.find_element(By.ID, "loginBtn")
    login_btn.click()


def test_successful_login(driver):
    """Test: Successful login with valid credentials."""
    login(driver, VALID_USERNAME, VALID_PASSWORD)
    # Validate redirection to dashboard
    assert "dashboard" in driver.current_url, "User not redirected to dashboard!"
    # Validate welcome message is displayed
    try:
        welcome = driver.find_element(By.ID, "welcomeMsg")
        assert welcome.is_displayed(), "Welcome message not visible!"
    except NoSuchElementException:
        pytest.fail("Welcome message element not found!")


def test_login_invalid_password(driver):
    """Test: Login with invalid password."""
    login(driver, VALID_USERNAME, INVALID_PASSWORD)
    # Validate error message
    try:
        error = driver.find_element(By.ID, "errorMsg")
        assert error.is_displayed(), "Error message not displayed!"
        assert "Invalid credentials" in error.text, f"Unexpected error text: {error.text}"
    except NoSuchElementException:
        pytest.fail("Error message element not found!")


def test_login_empty_fields(driver):
    """Test: Login with empty fields."""
    driver.get(LOGIN_URL)
    user_field = driver.find_element(By.ID, "username")
    pass_field = driver.find_element(By.ID, "password")
    user_field.clear()
    pass_field.clear()
    login_btn = driver.find_element(By.ID, "loginBtn")
    login_btn.click()
    # Validate required field messages
    try:
        user_error = driver.find_element(By.ID, "usernameError")
        pass_error = driver.find_element(By.ID, "passwordError")
        assert user_error.is_displayed(), "Username required message not shown!"
        assert pass_error.is_displayed(), "Password required message not shown!"
    except NoSuchElementException:
        pytest.fail("Validation message elements not found!")

if __name__ == "__main__":
    pytest.main(["-v", "--tb=short", "--maxfail=1", "test_login.py"])

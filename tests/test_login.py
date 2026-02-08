"""
Login Tests
Tests for login functionality
"""

import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from config.config import BASE_URL, VALID_USERNAME, VALID_PASSWORD


@pytest.mark.login
@pytest.mark.smoke
class TestLogin:
    """Test suite for login functionality"""
    
    def test_successful_login(self, driver, base_url):
        """
        Test successful login with valid credentials
        
        Test Steps:
        1. Navigate to login page
        2. Enter valid username
        3. Enter valid password
        4. Click login button
        5. Verify user is redirected to products page
        """
        # Navigate to login page
        driver.get(base_url)
        
        # Initialize page objects
        login_page = LoginPage(driver)
        products_page = ProductsPage(driver)
        
        # Perform login
        login_page.login(VALID_USERNAME, VALID_PASSWORD)
        
        # Verify successful login
        assert products_page.is_products_page_loaded(), "Products page did not load after login"
        assert "inventory" in driver.current_url, "URL does not contain 'inventory'"
    
    def test_login_with_invalid_username(self, driver, base_url):
        """
        Test login with invalid username
        
        Test Steps:
        1. Navigate to login page
        2. Enter invalid username
        3. Enter valid password
        4. Click login button
        5. Verify error message is displayed
        """
        driver.get(base_url)
        login_page = LoginPage(driver)
        
        # Attempt login with invalid username
        login_page.login("invalid_user", VALID_PASSWORD)
        
        # Verify error is displayed
        assert login_page.is_error_displayed(), "Error message not displayed"
        error_message = login_page.get_error_message()
        assert "Username and password do not match" in error_message, \
            f"Unexpected error message: {error_message}"
    
    def test_login_with_invalid_password(self, driver, base_url):
        """
        Test login with invalid password
        
        Test Steps:
        1. Navigate to login page
        2. Enter valid username
        3. Enter invalid password
        4. Click login button
        5. Verify error message is displayed
        """
        driver.get(base_url)
        login_page = LoginPage(driver)
        
        # Attempt login with invalid password
        login_page.login(VALID_USERNAME, "wrong_password")
        
        # Verify error is displayed
        assert login_page.is_error_displayed(), "Error message not displayed"
        error_message = login_page.get_error_message()
        assert "Username and password do not match" in error_message, \
            f"Unexpected error message: {error_message}"
    
    def test_login_with_empty_username(self, driver, base_url):
        """
        Test login with empty username
        
        Test Steps:
        1. Navigate to login page
        2. Leave username empty
        3. Enter valid password
        4. Click login button
        5. Verify error message is displayed
        """
        driver.get(base_url)
        login_page = LoginPage(driver)
        
        # Attempt login with empty username
        login_page.enter_password(VALID_PASSWORD)
        login_page.click_login_button()
        
        # Verify error is displayed
        assert login_page.is_error_displayed(), "Error message not displayed"
        error_message = login_page.get_error_message()
        assert "Username is required" in error_message, \
            f"Unexpected error message: {error_message}"
    
    def test_login_with_empty_password(self, driver, base_url):
        """
        Test login with empty password
        
        Test Steps:
        1. Navigate to login page
        2. Enter valid username
        3. Leave password empty
        4. Click login button
        5. Verify error message is displayed
        """
        driver.get(base_url)
        login_page = LoginPage(driver)
        
        # Attempt login with empty password
        login_page.enter_username(VALID_USERNAME)
        login_page.click_login_button()
        
        # Verify error is displayed
        assert login_page.is_error_displayed(), "Error message not displayed"
        error_message = login_page.get_error_message()
        assert "Password is required" in error_message, \
            f"Unexpected error message: {error_message}"
    
    @pytest.mark.regression
    def test_logout(self, driver, base_url):
        """
        Test logout functionality
        
        Test Steps:
        1. Login with valid credentials
        2. Click menu button
        3. Click logout
        4. Verify user is redirected to login page
        """
        driver.get(base_url)
        login_page = LoginPage(driver)
        products_page = ProductsPage(driver)
        
        # Login
        login_page.login(VALID_USERNAME, VALID_PASSWORD)
        assert products_page.is_products_page_loaded(), "Login failed"
        
        # Logout
        products_page.logout()
        
        # Verify redirected to login page
        assert driver.current_url == base_url, "Not redirected to login page after logout"
        assert login_page.is_element_visible(login_page.LOGIN_BUTTON), \
            "Login button not visible after logout"
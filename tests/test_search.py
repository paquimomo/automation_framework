"""
Search and Browse Tests
Tests for product search and browsing functionality
"""

import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from config.config import VALID_USERNAME, VALID_PASSWORD


@pytest.fixture(scope="function")
def logged_in_driver(driver, base_url):
    """
    Fixture that returns a driver with user already logged in
    
    Args:
        driver: WebDriver instance
        base_url: Base URL
        
    Returns:
        WebDriver with logged in session
    """
    driver.get(base_url)
    login_page = LoginPage(driver)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)
    return driver


@pytest.mark.search
@pytest.mark.smoke
class TestProductSearch:
    """Test suite for product search and browsing"""
    
    def test_products_displayed_after_login(self, logged_in_driver):
        """
        Test that products are displayed after login
        
        Test Steps:
        1. Login to application
        2. Verify products page is loaded
        3. Verify products are displayed
        """
        products_page = ProductsPage(logged_in_driver)
        
        # Verify products page loaded
        assert products_page.is_products_page_loaded(), "Products page did not load"
        
        # Verify products are displayed
        product_count = products_page.get_product_count()
        assert product_count > 0, "No products displayed on page"
        assert product_count == 6, f"Expected 6 products, but found {product_count}"
    
    def test_get_all_product_names(self, logged_in_driver):
        """
        Test retrieving all product names
        
        Test Steps:
        1. Login to application
        2. Get all product names
        3. Verify expected products are present
        """
        products_page = ProductsPage(logged_in_driver)
        
        # Get all product names
        product_names = products_page.get_all_product_names()
        
        # Verify expected products
        expected_products = [
            "Sauce Labs Backpack",
            "Sauce Labs Bike Light",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Fleece Jacket",
            "Sauce Labs Onesie",
            "Test.allTheThings() T-Shirt (Red)"
        ]
        
        assert len(product_names) == len(expected_products), \
            f"Expected {len(expected_products)} products, found {len(product_names)}"
        
        for expected_product in expected_products:
            assert expected_product in product_names, \
                f"Product '{expected_product}' not found in product list"
    
    def test_search_specific_product(self, logged_in_driver):
        """
        Test searching for a specific product
        
        Test Steps:
        1. Login to application
        2. Search for 'Backpack'
        3. Verify product is found
        """
        products_page = ProductsPage(logged_in_driver)
        
        # Search for product
        product_found = products_page.search_product_by_name("Backpack")
        
        # Verify product found
        assert product_found, "Product 'Backpack' not found"
    
    def test_search_non_existent_product(self, logged_in_driver):
        """
        Test searching for non-existent product
        
        Test Steps:
        1. Login to application
        2. Search for product that doesn't exist
        3. Verify product is not found
        """
        products_page = ProductsPage(logged_in_driver)
        
        # Search for non-existent product
        product_found = products_page.search_product_by_name("Non Existent Product")
        
        # Verify product not found
        assert not product_found, "Non-existent product should not be found"
    
    @pytest.mark.regression
    def test_sort_products_by_name_az(self, logged_in_driver):
        """
        Test sorting products by name (A to Z)
        
        Test Steps:
        1. Login to application
        2. Sort products by name (A-Z)
        3. Verify products are sorted correctly
        """
        products_page = ProductsPage(logged_in_driver)
        
        # Sort by name (A-Z)
        products_page.sort_products("az")
        
        # Get product names
        product_names = products_page.get_all_product_names()
        
        # Verify sorted correctly
        sorted_names = sorted(product_names)
        assert product_names == sorted_names, "Products not sorted A-Z correctly"
    
    @pytest.mark.regression
    def test_sort_products_by_name_za(self, logged_in_driver):
        """
        Test sorting products by name (Z to A)
        
        Test Steps:
        1. Login to application
        2. Sort products by name (Z-A)
        3. Verify products are sorted correctly
        """
        products_page = ProductsPage(logged_in_driver)
        
        # Sort by name (Z-A)
        products_page.sort_products("za")
        
        # Get product names
        product_names = products_page.get_all_product_names()
        
        # Verify sorted correctly
        sorted_names = sorted(product_names, reverse=True)
        assert product_names == sorted_names, "Products not sorted Z-A correctly"
    
    @pytest.mark.regression
    def test_sort_products_by_price_low_to_high(self, logged_in_driver):
        """
        Test sorting products by price (low to high)
        
        Test Steps:
        1. Login to application
        2. Sort products by price (low to high)
        3. Verify products are sorted correctly
        """
        products_page = ProductsPage(logged_in_driver)
        
        # Sort by price (low to high)
        products_page.sort_products("lohi")
        
        # Get product prices
        product_prices = products_page.get_all_product_prices()
        
        # Verify sorted correctly
        sorted_prices = sorted(product_prices)
        assert product_prices == sorted_prices, "Products not sorted by price (low-high) correctly"
    
    @pytest.mark.regression
    def test_sort_products_by_price_high_to_low(self, logged_in_driver):
        """
        Test sorting products by price (high to low)
        
        Test Steps:
        1. Login to application
        2. Sort products by price (high to low)
        3. Verify products are sorted correctly
        """
        products_page = ProductsPage(logged_in_driver)
        
        # Sort by price (high to low)
        products_page.sort_products("hilo")
        
        # Get product prices
        product_prices = products_page.get_all_product_prices()
        
        # Verify sorted correctly
        sorted_prices = sorted(product_prices, reverse=True)
        assert product_prices == sorted_prices, "Products not sorted by price (high-low) correctly"
    
    @pytest.mark.regression
    def test_product_prices_displayed(self, logged_in_driver):
        """
        Test that all products have prices displayed
        
        Test Steps:
        1. Login to application
        2. Get all product prices
        3. Verify all prices are valid numbers
        """
        products_page = ProductsPage(logged_in_driver)
        
        # Get all prices
        product_prices = products_page.get_all_product_prices()
        
        # Verify all prices are valid
        assert len(product_prices) > 0, "No prices found"
        
        for price in product_prices:
            assert isinstance(price, float), f"Invalid price format: {price}"
            assert price > 0, f"Price should be greater than 0: {price}"
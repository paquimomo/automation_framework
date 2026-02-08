import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.checkout_pages import CartPage, CheckoutPage, CheckoutOverviewPage, CheckoutCompletePage
from config.config import VALID_USERNAME, VALID_PASSWORD


@pytest.fixture(scope="function")
def logged_in_driver(driver, base_url):
    driver.get(base_url)
    login_page = LoginPage(driver)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)
    return driver


@pytest.mark.checkout
@pytest.mark.smoke
class TestShoppingCart:
    
    def test_add_single_product_to_cart(self, logged_in_driver):
        """
        Test adding a single product to cart
        
        Test Steps:
        1. Login to application
        2. Add product to cart
        3. Verify cart badge shows 1 item
        """
        products_page = ProductsPage(logged_in_driver)
        
        # Add product to cart
        products_page.add_product_to_cart_by_name("Sauce Labs Backpack")
        
        # Verify cart has 1 item
        cart_count = products_page.get_cart_item_count()
        assert cart_count == 1, f"Expected 1 item in cart, found {cart_count}"
    
    def test_add_multiple_products_to_cart(self, logged_in_driver):
        """
        Test adding multiple products to cart
        
        Test Steps:
        1. Login to application
        2. Add multiple products to cart
        3. Verify cart badge shows correct count
        """
        products_page = ProductsPage(logged_in_driver)
        
        # Add multiple products
        products_to_add = [
            "Sauce Labs Backpack",
            "Sauce Labs Bike Light",
            "Sauce Labs Bolt T-Shirt"
        ]
        
        for product in products_to_add:
            products_page.add_product_to_cart_by_name(product)
        
        # Verify cart count
        cart_count = products_page.get_cart_item_count()
        assert cart_count == len(products_to_add), \
            f"Expected {len(products_to_add)} items in cart, found {cart_count}"
    
    def test_remove_product_from_cart(self, logged_in_driver):
        """
        Test removing product from cart
        
        Test Steps:
        1. Login and add product to cart
        2. Remove product from cart
        3. Verify cart is empty
        """
        products_page = ProductsPage(logged_in_driver)
        
        # Add product
        products_page.add_product_to_cart_by_name("Sauce Labs Backpack")
        assert products_page.get_cart_item_count() == 1
        
        # Remove product
        products_page.remove_product_from_cart_by_name("Sauce Labs Backpack")
        
        # Verify cart is empty
        cart_count = products_page.get_cart_item_count()
        assert cart_count == 0, f"Expected empty cart, found {cart_count} items"
    
    def test_view_cart(self, logged_in_driver):
        """
        Test viewing shopping cart
        
        Test Steps:
        1. Login and add product to cart
        2. Navigate to cart page
        3. Verify product is in cart
        """
        products_page = ProductsPage(logged_in_driver)
        cart_page = CartPage(logged_in_driver)
        
        # Add product
        product_name = "Sauce Labs Backpack"
        products_page.add_product_to_cart_by_name(product_name)
        
        # Navigate to cart
        products_page.click_shopping_cart()
        
        # Verify product in cart
        assert cart_page.is_product_in_cart(product_name), \
            f"Product '{product_name}' not found in cart"


@pytest.mark.checkout
@pytest.mark.regression
class TestCheckoutProcess:
    """Test suite for complete checkout process"""
    
    def test_complete_checkout_flow(self, logged_in_driver):
        """
        Test complete checkout process
        
        Test Steps:
        1. Login to application
        2. Add product to cart
        3. Go to cart
        4. Proceed to checkout
        5. Fill checkout information
        6. Review order
        7. Complete purchase
        8. Verify order confirmation
        """
        # Initialize page objects
        products_page = ProductsPage(logged_in_driver)
        cart_page = CartPage(logged_in_driver)
        checkout_page = CheckoutPage(logged_in_driver)
        overview_page = CheckoutOverviewPage(logged_in_driver)
        complete_page = CheckoutCompletePage(logged_in_driver)
        
        # Step 1: Add product to cart
        product_name = "Sauce Labs Backpack"
        products_page.add_product_to_cart_by_name(product_name)
        
        # Step 2: Go to cart
        products_page.click_shopping_cart()
        assert cart_page.is_product_in_cart(product_name), "Product not in cart"
        
        # Step 3: Proceed to checkout
        cart_page.click_checkout()
        
        # Step 4: Fill checkout information
        checkout_page.fill_checkout_form(
            first_name="John",
            last_name="Doe",
            postal_code="12345"
        )
        checkout_page.click_continue()
        
        # Step 5: Review order
        item_total = overview_page.get_item_total()
        tax = overview_page.get_tax()
        total = overview_page.get_total()
        
        # Verify totals
        expected_total = round(item_total + tax, 2)
        assert total == expected_total, \
            f"Total mismatch. Expected {expected_total}, got {total}"
        
        # Step 6: Complete purchase
        overview_page.click_finish()
        
        # Step 7: Verify order confirmation
        assert complete_page.is_order_complete(), "Order completion page not displayed"
        confirmation_msg = complete_page.get_confirmation_message()
        assert "Thank you for your order" in confirmation_msg, \
            "Order confirmation message not found"
    
    def test_checkout_with_empty_first_name(self, logged_in_driver):
        """
        Test checkout with empty first name
        
        Test Steps:
        1. Add product and go to checkout
        2. Leave first name empty
        3. Fill other fields
        4. Click continue
        5. Verify error message
        """
        products_page = ProductsPage(logged_in_driver)
        cart_page = CartPage(logged_in_driver)
        checkout_page = CheckoutPage(logged_in_driver)
        
        # Add product and go to checkout
        products_page.add_product_to_cart_by_name("Sauce Labs Backpack")
        products_page.click_shopping_cart()
        cart_page.click_checkout()
        
        # Fill form with empty first name
        checkout_page.enter_last_name("Doe")
        checkout_page.enter_postal_code("12345")
        checkout_page.click_continue()
        
        # Verify error
        assert checkout_page.is_error_displayed(), "Error message not displayed"
        error_msg = checkout_page.get_error_message()
        assert "First Name is required" in error_msg, \
            f"Unexpected error message: {error_msg}"
    
    def test_checkout_with_empty_last_name(self, logged_in_driver):
        """Test checkout with empty last name"""
        products_page = ProductsPage(logged_in_driver)
        cart_page = CartPage(logged_in_driver)
        checkout_page = CheckoutPage(logged_in_driver)
        
        # Add product and go to checkout
        products_page.add_product_to_cart_by_name("Sauce Labs Backpack")
        products_page.click_shopping_cart()
        cart_page.click_checkout()
        
        # Fill form with empty last name
        checkout_page.enter_first_name("John")
        checkout_page.enter_postal_code("12345")
        checkout_page.click_continue()
        
        # Verify error
        assert checkout_page.is_error_displayed(), "Error message not displayed"
        error_msg = checkout_page.get_error_message()
        assert "Last Name is required" in error_msg, \
            f"Unexpected error message: {error_msg}"
    
    def test_checkout_with_empty_postal_code(self, logged_in_driver):
        """Test checkout with empty postal code"""
        products_page = ProductsPage(logged_in_driver)
        cart_page = CartPage(logged_in_driver)
        checkout_page = CheckoutPage(logged_in_driver)
        
        # Add product and go to checkout
        products_page.add_product_to_cart_by_name("Sauce Labs Backpack")
        products_page.click_shopping_cart()
        cart_page.click_checkout()
        
        # Fill form with empty postal code
        checkout_page.enter_first_name("John")
        checkout_page.enter_last_name("Doe")
        checkout_page.click_continue()
        
        # Verify error
        assert checkout_page.is_error_displayed(), "Error message not displayed"
        error_msg = checkout_page.get_error_message()
        assert "Postal Code is required" in error_msg, \
            f"Unexpected error message: {error_msg}"
    
    @pytest.mark.regression
    def test_checkout_multiple_items(self, logged_in_driver):
        """
        Test checkout with multiple items
        
        Test Steps:
        1. Add multiple products to cart
        2. Complete checkout process
        3. Verify all items in order
        """
        products_page = ProductsPage(logged_in_driver)
        cart_page = CartPage(logged_in_driver)
        checkout_page = CheckoutPage(logged_in_driver)
        overview_page = CheckoutOverviewPage(logged_in_driver)
        complete_page = CheckoutCompletePage(logged_in_driver)
        
        # Add multiple products
        products = [
            "Sauce Labs Backpack",
            "Sauce Labs Bike Light",
            "Sauce Labs Bolt T-Shirt"
        ]
        
        for product in products:
            products_page.add_product_to_cart_by_name(product)
        
        # Verify cart count
        assert products_page.get_cart_item_count() == len(products)
        
        # Go to cart and checkout
        products_page.click_shopping_cart()
        
        # Verify all products in cart
        for product in products:
            assert cart_page.is_product_in_cart(product), \
                f"Product '{product}' not found in cart"
        
        cart_page.click_checkout()
        
        # Fill checkout form
        checkout_page.fill_checkout_form("John", "Doe", "12345")
        checkout_page.click_continue()
        
        # Complete order
        overview_page.click_finish()
        
        # Verify completion
        assert complete_page.is_order_complete(), "Order not completed"
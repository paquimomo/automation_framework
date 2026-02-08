from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from typing import List


class ProductsPage(BasePage):
    
    # Locators
    PAGE_TITLE = (By.CLASS_NAME, "title")
    PRODUCT_SORT_DROPDOWN = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    
    # Shopping cart
    SHOPPING_CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    SHOPPING_CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    
    # Product items
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_DESCRIPTIONS = (By.CLASS_NAME, "inventory_item_desc")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "button[id^='add-to-cart']")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "button[id^='remove']")
    
    # Menu
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.logger.info("Products Page initialized")
    
    def get_page_title(self) -> str:
        self.logger.debug("Getting page title")
        return self.get_text(self.PAGE_TITLE)
    
    def is_products_page_loaded(self) -> bool:
        self.logger.debug("Checking if products page is loaded")
        return self.is_element_visible(self.PAGE_TITLE) and \
               "Products" in self.get_page_title()
    
    # Search/Filter methods
    def sort_products(self, option: str):
        self.logger.info(f"Sorting products by: {option}")
        dropdown = self.find_element(self.PRODUCT_SORT_DROPDOWN)
        
        from selenium.webdriver.support.ui import Select
        select = Select(dropdown)
        select.select_by_value(option)
    
    def get_all_product_names(self) -> List[str]:
        self.logger.info("Getting all product names")
        elements = self.find_elements(self.PRODUCT_NAMES)
        return [element.text for element in elements]
    
    def get_all_product_prices(self) -> List[float]:
        self.logger.info("Getting all product prices")
        elements = self.find_elements(self.PRODUCT_PRICES)
        prices = []
        for element in elements:
            price_text = element.text.replace('$', '')
            prices.append(float(price_text))
        return prices
    
    def get_product_count(self) -> int:
        items = self.find_elements(self.INVENTORY_ITEMS)
        count = len(items)
        self.logger.info(f"Found {count} products on page")
        return count
    
    def search_product_by_name(self, product_name: str) -> bool:
        self.logger.info(f"Searching for product: {product_name}")
        product_names = self.get_all_product_names()
        
        for name in product_names:
            if product_name.lower() in name.lower():
                self.logger.info(f"Product found: {name}")
                return True
        
        self.logger.warning(f"Product not found: {product_name}")
        return False
    
    # Cart methods
    def add_product_to_cart_by_name(self, product_name: str):
        self.logger.info(f"Adding product to cart: {product_name}")
        
        product_id = product_name.lower().replace(" ", "-")
        button_locator = (By.ID, f"add-to-cart-{product_id}")
        
        self.click(button_locator)
        self.logger.info(f"Product added to cart: {product_name}")
    
    def remove_product_from_cart_by_name(self, product_name: str):
        self.logger.info(f"Removing product from cart: {product_name}")
        
        product_id = product_name.lower().replace(" ", "-")
        button_locator = (By.ID, f"remove-{product_id}")
        
        self.click(button_locator)
        self.logger.info(f"Product removed from cart: {product_name}")
    
    def get_cart_item_count(self) -> int:
        if self.is_element_visible(self.SHOPPING_CART_BADGE):
            count_text = self.get_text(self.SHOPPING_CART_BADGE)
            count = int(count_text)
            self.logger.info(f"Cart contains {count} items")
            return count
        else:
            self.logger.info("Cart is empty")
            return 0
    
    def click_shopping_cart(self):
        self.logger.info("Navigating to shopping cart")
        self.click(self.SHOPPING_CART_LINK)
    
    # Menu methods
    def open_menu(self):
        self.logger.info("Opening sidebar menu")
        self.click(self.MENU_BUTTON)
    
    def logout(self):
        self.logger.info("Logging out")
        self.open_menu()
        self.click(self.LOGOUT_LINK)
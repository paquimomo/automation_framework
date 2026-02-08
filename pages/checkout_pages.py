from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from typing import List


class CartPage(BasePage):
    
    # Locators
    PAGE_TITLE = (By.CLASS_NAME, "title")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "button[id^='remove']")
    
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.logger.info("Cart Page initialized")
    
    def get_cart_item_count(self) -> int:
        items = self.find_elements(self.CART_ITEMS)
        count = len(items)
        self.logger.info(f"Cart contains {count} items")
        return count
    
    def get_cart_item_names(self) -> List[str]:
        self.logger.info("Getting cart item names")
        elements = self.find_elements(self.CART_ITEM_NAMES)
        return [element.text for element in elements]
    
    def is_product_in_cart(self, product_name: str) -> bool:
        cart_items = self.get_cart_item_names()
        return product_name in cart_items
    
    def click_checkout(self):
        self.logger.info("Clicking checkout button")
        self.click(self.CHECKOUT_BUTTON)
    
    def continue_shopping(self):
        self.logger.info("Continuing shopping")
        self.click(self.CONTINUE_SHOPPING_BUTTON)


class CheckoutPage(BasePage):
    
    # Locators
    PAGE_TITLE = (By.CLASS_NAME, "title")
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.logger.info("Checkout Page initialized")
    
    def enter_first_name(self, first_name: str):
        self.logger.info(f"Entering first name: {first_name}")
        self.send_keys(self.FIRST_NAME_INPUT, first_name)
    
    def enter_last_name(self, last_name: str):
        self.logger.info(f"Entering last name: {last_name}")
        self.send_keys(self.LAST_NAME_INPUT, last_name)
    
    def enter_postal_code(self, postal_code: str):
        self.logger.info(f"Entering postal code: {postal_code}")
        self.send_keys(self.POSTAL_CODE_INPUT, postal_code)
    
    def fill_checkout_form(self, first_name: str, last_name: str, postal_code: str):
        self.logger.info("Filling checkout form")
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)
    
    def click_continue(self):
        self.logger.info("Clicking continue button")
        self.click(self.CONTINUE_BUTTON)
    
    def is_error_displayed(self) -> bool:
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)


class CheckoutOverviewPage(BasePage):
    
    # Locators
    PAGE_TITLE = (By.CLASS_NAME, "title")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_TOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON = (By.ID, "cancel")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.logger.info("Checkout Overview Page initialized")
    
    def get_item_total(self) -> float:
        text = self.get_text(self.ITEM_TOTAL)
        price = text.split('$')[1]
        return float(price)
    
    def get_tax(self) -> float:
        text = self.get_text(self.TAX)
        price = text.split('$')[1]
        return float(price)
    
    def get_total(self) -> float:
        text = self.get_text(self.TOTAL)
        price = text.split('$')[1]
        return float(price)
    
    def click_finish(self):
        self.logger.info("Clicking finish button")
        self.click(self.FINISH_BUTTON)


class CheckoutCompletePage(BasePage):
    
    # Locators
    PAGE_TITLE = (By.CLASS_NAME, "title")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT = (By.CLASS_NAME, "complete-text")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.logger.info("Checkout Complete Page initialized")
    
    def is_order_complete(self) -> bool:
        return self.is_element_visible(self.COMPLETE_HEADER)
    
    def get_confirmation_message(self) -> str:
        return self.get_text(self.COMPLETE_HEADER)
    
    def click_back_home(self):
        self.logger.info("Returning to products page")
        self.click(self.BACK_HOME_BUTTON)
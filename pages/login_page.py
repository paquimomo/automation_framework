from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    
    # Locators - Using data-test attributes (most robust)
    USERNAME_INPUT = (By.CSS_SELECTOR, "[data-test='username']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "[data-test='password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "[data-test='login-button']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    ERROR_BUTTON = (By.CSS_SELECTOR, ".error-button")
    
    # Alternative locators (fallback)
    USERNAME_INPUT_ALT = (By.ID, "user-name")
    PASSWORD_INPUT_ALT = (By.ID, "password")
    LOGIN_BUTTON_ALT = (By.ID, "login-button")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.logger.info("Login Page initialized")
    
    def enter_username(self, username: str):
        self.logger.info(f"Entering username: {username}")
        self.send_keys(self.USERNAME_INPUT, username)
    
    def enter_password(self, password: str):
        self.logger.info("Entering password: ********")
        self.send_keys(self.PASSWORD_INPUT, password)
    
    def click_login_button(self):
        self.logger.info("Clicking login button")
        self.click(self.LOGIN_BUTTON)
    
    def login(self, username: str, password: str):
        self.logger.info(f"Performing login for user: {username}")
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
    
    def is_error_displayed(self) -> bool:
        self.logger.debug("Checking if error message is displayed")
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    def get_error_message(self) -> str:
        self.logger.info("Getting error message")
        return self.get_text(self.ERROR_MESSAGE)
    
    def close_error_message(self):
        if self.is_element_visible(self.ERROR_BUTTON):
            self.logger.info("Closing error message")
            self.click(self.ERROR_BUTTON)
    
    def clear_credentials(self):
        self.logger.info("Clearing login credentials")
        username_field = self.find_element(self.USERNAME_INPUT)
        password_field = self.find_element(self.PASSWORD_INPUT)
        username_field.clear()
        password_field.clear()
    
    def is_login_button_enabled(self) -> bool:
        button = self.find_element(self.LOGIN_BUTTON)
        return button.is_enabled()
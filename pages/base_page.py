"""
Base Page Object Model
Contains common methods used by all page objects
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from typing import List, Tuple
from utils.logger import get_logger


class BasePage:
    
    def __init__(self, driver: WebDriver, timeout: int = 20):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)
        self.logger = get_logger(self.__class__.__name__)
    
    # Navigation methods
    def open_url(self, url: str):
        self.logger.info(f"Opening URL: {url}")
        self.driver.get(url)
    
    def get_current_url(self) -> str:
        """Get current URL"""
        return self.driver.current_url
    
    def get_page_title(self) -> str:
        """Get page title"""
        return self.driver.title
    
    # Wait methods
    def wait_for_element(self, locator: Tuple[By, str], timeout: int = None) -> WebElement:
        wait_time = timeout if timeout else self.timeout
        self.logger.debug(f"Waiting for element: {locator}")
        
        try:
            element = WebDriverWait(self.driver, wait_time).until(
                EC.presence_of_element_located(locator)
            )
            return element
        except TimeoutException:
            self.logger.error(f"Element not found: {locator}")
            raise
    
    def wait_for_element_visible(self, locator: Tuple[By, str], timeout: int = None) -> WebElement:
        wait_time = timeout if timeout else self.timeout
        self.logger.debug(f"Waiting for element to be visible: {locator}")
        
        try:
            element = WebDriverWait(self.driver, wait_time).until(
                EC.visibility_of_element_located(locator)
            )
            return element
        except TimeoutException:
            self.logger.error(f"Element not visible: {locator}")
            raise
    
    def wait_for_element_clickable(self, locator: Tuple[By, str], timeout: int = None) -> WebElement:
        wait_time = timeout if timeout else self.timeout
        self.logger.debug(f"Waiting for element to be clickable: {locator}")
        
        try:
            element = WebDriverWait(self.driver, wait_time).until(
                EC.element_to_be_clickable(locator)
            )
            return element
        except TimeoutException:
            self.logger.error(f"Element not clickable: {locator}")
            raise
    
    def wait_for_url_contains(self, text: str, timeout: int = None):
        wait_time = timeout if timeout else self.timeout
        self.logger.debug(f"Waiting for URL to contain: {text}")
        
        try:
            WebDriverWait(self.driver, wait_time).until(
                EC.url_contains(text)
            )
        except TimeoutException:
            self.logger.error(f"URL does not contain: {text}")
            raise
    
    # Element interaction methods
    def find_element(self, locator: Tuple[By, str]) -> WebElement:
        self.logger.debug(f"Finding element: {locator}")
        return self.driver.find_element(*locator)
    
    def find_elements(self, locator: Tuple[By, str]) -> List[WebElement]:
        self.logger.debug(f"Finding elements: {locator}")
        return self.driver.find_elements(*locator)
    
    def click(self, locator: Tuple[By, str]):
        self.logger.info(f"Clicking element: {locator}")
        element = self.wait_for_element_clickable(locator)
        element.click()
    
    def send_keys(self, locator: Tuple[By, str], text: str):
        self.logger.info(f"Sending text to element: {locator}")
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator: Tuple[By, str]) -> str:
        self.logger.debug(f"Getting text from element: {locator}")
        element = self.wait_for_element_visible(locator)
        return element.text
    
    def get_attribute(self, locator: Tuple[By, str], attribute: str) -> str:
        self.logger.debug(f"Getting attribute '{attribute}' from element: {locator}")
        element = self.wait_for_element(locator)
        return element.get_attribute(attribute)
    
    def is_element_present(self, locator: Tuple[By, str]) -> bool:
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False
    
    def is_element_visible(self, locator: Tuple[By, str]) -> bool:
        try:
            element = self.driver.find_element(*locator)
            return element.is_displayed()
        except NoSuchElementException:
            return False
    
    # JavaScript methods
    def scroll_to_element(self, locator: Tuple[By, str]):
        self.logger.debug(f"Scrolling to element: {locator}")
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
    
    def scroll_to_top(self):
        self.logger.debug("Scrolling to top of page")
        self.driver.execute_script("window.scrollTo(0, 0);")
    
    def scroll_to_bottom(self):
        self.logger.debug("Scrolling to bottom of page")
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    
    def execute_script(self, script: str, *args):
        self.logger.debug(f"Executing JavaScript: {script}")
        return self.driver.execute_script(script, *args)
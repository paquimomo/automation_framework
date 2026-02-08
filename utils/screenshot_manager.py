"""
Screenshot Utility
Handles screenshot capture and management
"""

from datetime import datetime
from pathlib import Path
from selenium.webdriver.remote.webdriver import WebDriver
from PIL import Image
import io


class ScreenshotManager:
    """Manages screenshot capture and storage"""
    
    def __init__(self, driver: WebDriver, screenshots_dir: Path):
        """
        Initialize Screenshot Manager
        
        Args:
            driver: Selenium WebDriver instance
            screenshots_dir: Directory to save screenshots
        """
        self.driver = driver
        self.screenshots_dir = Path(screenshots_dir)
        self.screenshots_dir.mkdir(exist_ok=True)
    
    def take_screenshot(self, name: str = "screenshot") -> str:
        """
        Take a screenshot and save it
        
        Args:
            name: Name for the screenshot file
            
        Returns:
            Path to saved screenshot
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.png"
        filepath = self.screenshots_dir / filename
        
        # Take screenshot
        self.driver.save_screenshot(str(filepath))
        
        return str(filepath)
    
    def take_element_screenshot(self, element, name: str = "element") -> str:
        """
        Take screenshot of specific element
        
        Args:
            element: WebElement to screenshot
            name: Name for the screenshot file
            
        Returns:
            Path to saved screenshot
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.png"
        filepath = self.screenshots_dir / filename
        
        # Take element screenshot
        element.screenshot(str(filepath))
        
        return str(filepath)
    
    def take_full_page_screenshot(self, name: str = "fullpage") -> str:
        """
        Take full page screenshot (scrolling)
        
        Args:
            name: Name for the screenshot file
            
        Returns:
            Path to saved screenshot
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.png"
        filepath = self.screenshots_dir / filename
        
        # Get page dimensions
        total_height = self.driver.execute_script("return document.body.scrollHeight")
        viewport_height = self.driver.execute_script("return window.innerHeight")
        total_width = self.driver.execute_script("return document.body.scrollWidth")
        
        # Take screenshots while scrolling
        screenshots = []
        offset = 0
        
        while offset < total_height:
            self.driver.execute_script(f"window.scrollTo(0, {offset});")
            img = Image.open(io.BytesIO(self.driver.get_screenshot_as_png()))
            screenshots.append(img)
            offset += viewport_height
        
        # Stitch images together
        stitched_image = Image.new('RGB', (total_width, total_height))
        offset = 0
        
        for img in screenshots:
            stitched_image.paste(img, (0, offset))
            offset += img.size[1]
        
        stitched_image.save(str(filepath))
        
        # Scroll back to top
        self.driver.execute_script("window.scrollTo(0, 0);")
        
        return str(filepath)
    
    def cleanup_old_screenshots(self, days: int = 7):
        """
        Delete screenshots older than specified days
        
        Args:
            days: Number of days to keep screenshots
        """
        current_time = datetime.now()
        
        for screenshot in self.screenshots_dir.glob("*.png"):
            file_modified = datetime.fromtimestamp(screenshot.stat().st_mtime)
            if (current_time - file_modified).days > days:
                screenshot.unlink()
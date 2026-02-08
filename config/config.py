import os
from pathlib import Path

# Base paths
BASE_DIR = Path(__file__).resolve().parent.parent
SCREENSHOTS_DIR = BASE_DIR / "screenshots"
REPORTS_DIR = BASE_DIR / "reports"
LOGS_DIR = BASE_DIR / "logs"

# Create directories if they don't exist
SCREENSHOTS_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# Browser Configuration
BROWSER = os.getenv("BROWSER", "chrome")
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
IMPLICIT_WAIT = 10  # seconds
EXPLICIT_WAIT = 20  # seconds
PAGE_LOAD_TIMEOUT = 30  # seconds

# Application Under Test
BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")

# Test Data
VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"
INVALID_USERNAME = "invalid_user"
INVALID_PASSWORD = "wrong_password"

# Screenshot Configuration
SCREENSHOT_ON_FAILURE = True
SCREENSHOT_ON_SUCCESS = False

# Logging Configuration
LOG_LEVEL = "INFO"  

# Test Configuration
RETRY_COUNT = 0  
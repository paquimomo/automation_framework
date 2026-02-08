import pytest
import tempfile
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from datetime import datetime
from pathlib import Path

from config.config import (
    BROWSER, HEADLESS, IMPLICIT_WAIT, PAGE_LOAD_TIMEOUT,
    BASE_URL, SCREENSHOTS_DIR, SCREENSHOT_ON_FAILURE
)
from utils.logger import get_logger
from utils.screenshot_manager import ScreenshotManager

logger = get_logger(__name__)


def pytest_configure(config):
    Path("reports").mkdir(exist_ok=True)
    Path("screenshots").mkdir(exist_ok=True)
    Path("logs").mkdir(exist_ok=True)

    logger.info("=" * 70)
    logger.info("TEST EXECUTION STARTED")
    logger.info("=" * 70)


def pytest_unconfigure(config):
    logger.info("=" * 70)
    logger.info("TEST EXECUTION COMPLETED")
    logger.info("=" * 70)


@pytest.fixture(scope="session")
def browser_name():
    return BROWSER


@pytest.fixture(scope="function")
def driver(request, browser_name):
    logger.info(f"Initializing {browser_name} browser")

    if browser_name.lower() == "chrome":
        options = webdriver.ChromeOptions()

        options = webdriver.ChromeOptions()

        if HEADLESS:
            options.add_argument("--headless=new")

        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")

        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
            "safebrowsing.enabled": False,
            "safebrowsing.password_protection_enabled": False
        }

        options.add_experimental_option("prefs", prefs)

        options.add_argument("--disable-sync")
        options.add_argument("--disable-background-networking")
        options.add_argument("--disable-component-update")
        options.add_argument("--disable-default-apps")
        options.add_argument("--disable-features=EnablePasswordsAccountStorage")
        options.add_argument("--disable-features=PasswordManagerEnableSave")
        options.add_argument("--disable-features=PasswordManagerOnboarding")
        options.add_argument("--disable-features=PasswordLeakDetection")

        import tempfile
        profile_dir = tempfile.mkdtemp()
        options.add_argument(f"--user-data-dir={profile_dir}")
        options.add_argument("--profile-directory=Default")

        service = Service()
        driver = webdriver.Chrome(service=service, options=options)

    elif browser_name.lower() == "firefox":
        options = webdriver.FirefoxOptions()
        if HEADLESS:
            options.add_argument("--headless")

        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)

    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    driver.implicitly_wait(IMPLICIT_WAIT)
    driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
    driver.maximize_window()

    logger.info(f"Browser initialized: {browser_name}")

    yield driver

    logger.info("Closing browser")
    driver.quit()


@pytest.fixture(scope="function")
def screenshot_manager(driver):
    return ScreenshotManager(driver, SCREENSHOTS_DIR)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        if "driver" in item.funcargs:
            driver = item.funcargs["driver"]

            if report.failed and SCREENSHOT_ON_FAILURE:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                test_name = item.name
                screenshot_name = f"FAILED_{test_name}_{timestamp}.png"
                screenshot_path = SCREENSHOTS_DIR / screenshot_name

                try:
                    driver.save_screenshot(str(screenshot_path))
                    logger.error(f"Test failed. Screenshot saved: {screenshot_path}")
                except Exception as e:
                    logger.error(f"Failed to capture screenshot: {e}")


@pytest.fixture(scope="function")
def base_url():
    return BASE_URL


@pytest.fixture(scope="function", autouse=True)
def test_logger(request):
    test_name = request.node.name

    logger.info("-" * 70)
    logger.info(f"TEST STARTED: {test_name}")
    logger.info("-" * 70)

    yield

    logger.info("-" * 70)
    logger.info(f"TEST COMPLETED: {test_name}")
    logger.info("-" * 70)


@pytest.fixture
def valid_credentials():
    from config.config import VALID_USERNAME, VALID_PASSWORD
    return {
        "username": VALID_USERNAME,
        "password": VALID_PASSWORD
    }


@pytest.fixture
def invalid_credentials():
    from config.config import INVALID_USERNAME, INVALID_PASSWORD
    return {
        "username": INVALID_USERNAME,
        "password": INVALID_PASSWORD
    }


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to run tests: chrome, firefox"
    )

    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run tests in headless mode"
    )

    parser.addoption(
        "--base-url",
        action="store",
        default=BASE_URL,
        help="Base URL for application"
    )

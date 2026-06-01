import os
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from database.db_handler import DatabaseHandler


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run Selenium tests in headless Chrome.",
    )


@pytest.fixture(scope="session")
def db():
    """Manage the database connection for the test session."""
    handler = DatabaseHandler()
    yield handler
    handler.close()


@pytest.fixture(scope="function")
def driver(request):
    """Initialize the Selenium WebDriver."""
    chrome_options = Options()

    # Headless mode is required for CI/CD execution.
    if os.getenv("GITHUB_ACTIONS") == "true" or request.config.getoption("--headless"):
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.maximize_window()

    yield driver

    driver.quit()


@pytest.fixture(scope="session")
def demo_app_url():
    """Local URL for the HTML app that simulates a component platform."""
    demo_file = Path(__file__).resolve().parents[1] / "demo_app" / "component_catalog.html"
    return demo_file.as_uri()

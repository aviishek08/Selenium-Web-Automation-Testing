from pathlib import Path
import pytest
from selenium import webdriver

@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()

    # Run Chrome without opening a visible browser window
    options.add_argument("--headless=new")

    # Set browser window dimensions
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)

    yield driver

    # Capture a screenshot if the test fails
    report = getattr(request.node, "rep_call", None)

    if report and report.failed:
        screenshots_dir = Path(__file__).parent / "screenshots"
        screenshots_dir.mkdir(exist_ok=True)

        screenshot_path = screenshots_dir / f"{request.node.name}.png"

        driver.save_screenshot(str(screenshot_path))

    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    setattr(item, f"rep_{report.when}", report)

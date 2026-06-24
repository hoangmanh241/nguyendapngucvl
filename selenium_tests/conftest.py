import pytest
import os
from selenium import webdriver
from datetime import datetime

@pytest.fixture(scope="function")
def browser():
    # Setup Chrome options
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless") # Uncomment to run in background
    options.add_argument("--start-maximized")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    
    # Initialize WebDriver (Selenium 4.6+ automatically manages drivers)
    driver = webdriver.Chrome(options=options)
    
    # Set implicit wait
    driver.implicitly_wait(10)
    
    yield driver
    
    # Teardown
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    pytest_html = item.config.pluginmanager.getplugin("html")
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extra", [])
    
    if report.when == "call":
        # Always add URL to report
        if hasattr(item, "funcargs") and "browser" in item.funcargs:
            driver = item.funcargs["browser"]
            extra.append(pytest_html.extras.url(driver.current_url))
            
            # Take screenshot on failure
            if report.failed:
                timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
                screenshot_path = os.path.join(
                    os.path.dirname(__file__), "reports", f"fail_{timestamp}.png"
                )
                os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
                driver.save_screenshot(screenshot_path)
                
                # Add screenshot to HTML report
                extra.append(pytest_html.extras.image(screenshot_path))
                
        report.extra = extra

def pytest_html_report_title(report):
    report.title = "Báo cáo Kiểm thử Tự động Hệ thống HR Management"

def pytest_sessionfinish(session, exitstatus):
    import webbrowser
    import os
    htmlpath = getattr(session.config.option, 'htmlpath', None)
    if htmlpath:
        report_path = os.path.abspath(htmlpath)
        try:
            print(f"\n[INFO] Tu dong mo bao cao HTML tai: {report_path}")
            webbrowser.open(f"file:///{report_path}")
        except Exception:
            pass

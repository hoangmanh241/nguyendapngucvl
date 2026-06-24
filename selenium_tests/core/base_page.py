from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url):
        self.driver.get(url)

    def find(self, *locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, *locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        # Optional: scroll to element to ensure visibility
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.5) # small pause for animations
        element.click()

    def type_text(self, text, *locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.clear()
        element.send_keys(text)

    def set_date_value(self, date_str, *locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("""
            var element = arguments[0];
            var value = arguments[1];
            var nativeInputValueSetter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
            nativeInputValueSetter.call(element, value);
            var event = new Event('input', { bubbles: true});
            element.dispatchEvent(event);
        """, element, date_str)
        time.sleep(0.5)

    def select_by_value(self, value, *locator):
        from selenium.webdriver.support.ui import Select
        element = Select(self.find(*locator))
        element.select_by_value(value)

    def select_by_index(self, index, *locator):
        from selenium.webdriver.support.ui import Select
        element = Select(self.find(*locator))
        element.select_by_index(index)
        
    def wait_for_url_contains(self, text):
        self.wait.until(EC.url_contains(text))

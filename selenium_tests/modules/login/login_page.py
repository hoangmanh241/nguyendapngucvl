from selenium.webdriver.common.by import By
from core.base_page import BasePage

class LoginPage(BasePage):
    URL = "http://localhost:3000/login"
    
    USERNAME_INPUT = (By.CSS_SELECTOR, "input[type='text']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        super().__init__(driver)

    def login(self, username, password):
        self.open(self.URL)
        self.type_text(username, *self.USERNAME_INPUT)
        self.type_text(password, *self.PASSWORD_INPUT)
        self.click(*self.LOGIN_BUTTON)
        import time
        time.sleep(2) # Wait for API response and token to be saved
        self.wait.until(lambda d: "login" not in d.current_url)

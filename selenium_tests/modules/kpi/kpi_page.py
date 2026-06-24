from selenium.webdriver.common.by import By
from core.base_page import BasePage
import time

class KpiPage(BasePage):
    URL = "http://localhost:3000/kpi/create"

    EMP_SELECT = (By.XPATH, "//select[option[contains(text(), 'Chọn nhân viên')]]")
    PERIOD_INPUT = (By.CSS_SELECTOR, "input[placeholder='Q1 2026']")
    FEEDBACK_INPUT = (By.CSS_SELECTOR, "textarea[placeholder='Nhận xét về hiệu suất làm việc...']")
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        super().__init__(driver)

    def create_kpi(self, period, feedback):
        self.open(self.URL)
        time.sleep(1)
        self.select_by_index(1, *self.EMP_SELECT)
        self.type_text(period, *self.PERIOD_INPUT)
        self.type_text(feedback, *self.FEEDBACK_INPUT)
        
        # Move the first range slider slightly just as interaction
        sliders = self.driver.find_elements(By.CSS_SELECTOR, "input[type='range']")
        if sliders:
            sliders[0].send_keys("8")
            
        self.click(*self.SUBMIT_BTN)
        self.wait_for_url_contains("/kpi")
        time.sleep(1)

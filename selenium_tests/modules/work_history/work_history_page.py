from selenium.webdriver.common.by import By
from core.base_page import BasePage
import time

class WorkHistoryPage(BasePage):
    URL = "http://localhost:3000/work-histories"

    EMP_SELECT = (By.XPATH, "//select[option[contains(text(), 'Chọn nhân viên')]]")
    DATE_INPUT = (By.CSS_SELECTOR, "input[type='date']")
    TYPE_SELECT = (By.XPATH, "//select[option[@value='Điều chuyển']]")
    TITLE_INPUT = (By.CSS_SELECTOR, "input[placeholder='Tiêu đề']")
    FROM_DEPT_INPUT = (By.CSS_SELECTOR, "input[placeholder='Phòng ban cũ']")
    TO_DEPT_INPUT = (By.CSS_SELECTOR, "input[placeholder='Phòng ban mới']")
    FROM_POS_INPUT = (By.CSS_SELECTOR, "input[placeholder='Chức vụ cũ']")
    TO_POS_INPUT = (By.CSS_SELECTOR, "input[placeholder='Chức vụ mới']")
    DESC_INPUT = (By.CSS_SELECTOR, "textarea[placeholder='Ghi chú chi tiết']")
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        super().__init__(driver)

    def add_work_history(self, title, from_dept, to_dept, from_pos, to_pos, desc):
        self.open(self.URL)
        time.sleep(1)
        # Select the last added employee (or at index 1)
        self.select_by_index(1, *self.EMP_SELECT)
        self.type_text(title, *self.TITLE_INPUT)
        self.type_text(from_dept, *self.FROM_DEPT_INPUT)
        self.type_text(to_dept, *self.TO_DEPT_INPUT)
        self.type_text(from_pos, *self.FROM_POS_INPUT)
        self.type_text(to_pos, *self.TO_POS_INPUT)
        self.type_text(desc, *self.DESC_INPUT)
        
        self.click(*self.SUBMIT_BTN)
        time.sleep(1) # wait for table to update

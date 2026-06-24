from selenium.webdriver.common.by import By
from core.base_page import BasePage
import time

class EmployeePage(BasePage):
    URL = "http://localhost:3000/employees/create"

    FULL_NAME_INPUT = (By.NAME, "fullName")
    BIRTH_DATE_INPUT = (By.NAME, "birthDate")
    ADDRESS_INPUT = (By.NAME, "address")
    EMAIL_INPUT = (By.NAME, "email")
    PHONE_INPUT = (By.NAME, "phoneNumber")
    DEPT_SELECT = (By.NAME, "departmentId")
    POS_SELECT = (By.NAME, "positionId")
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        super().__init__(driver)

    def create_employee(self, full_name, birth_date, address, email, phone):
        self.open(self.URL)
        # Wait for API to load dropdowns
        time.sleep(1)
        self.type_text(full_name, *self.FULL_NAME_INPUT)
        self.set_date_value(birth_date, *self.BIRTH_DATE_INPUT)
        self.type_text(address, *self.ADDRESS_INPUT)
        self.type_text(email, *self.EMAIL_INPUT)
        self.type_text(phone, *self.PHONE_INPUT)
        
        # Select first available option in dropdowns
        self.select_by_index(1, *self.DEPT_SELECT)
        self.select_by_index(1, *self.POS_SELECT)
        
        self.click(*self.SUBMIT_BTN)
        self.wait_for_url_contains("/employees")
        time.sleep(1)

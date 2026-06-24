from selenium.webdriver.common.by import By
from core.base_page import BasePage
import time

class ContractPage(BasePage):
    URL = "http://localhost:3000/contracts"

    CONTRACT_NUM_INPUT = (By.CSS_SELECTOR, "input[placeholder='Số hợp đồng']")
    EMP_SELECT = (By.XPATH, "//select[option[contains(text(), 'Chọn nhân viên')]]")
    TYPE_SELECT = (By.XPATH, "//select[option[@value='Full-time']]")
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        super().__init__(driver)

    def add_contract(self, contract_num):
        self.open(self.URL)
        time.sleep(1)
        self.type_text(contract_num, *self.CONTRACT_NUM_INPUT)
        self.select_by_index(1, *self.EMP_SELECT)
        
        self.click(*self.SUBMIT_BTN)
        time.sleep(1)

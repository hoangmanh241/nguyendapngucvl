import pytest
import time
import sys
import os

# Add parent directory to path to import pages
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modules.login.login_page import LoginPage
from modules.employee.employee_page import EmployeePage
from modules.work_history.work_history_page import WorkHistoryPage
from modules.kpi.kpi_page import KpiPage
from modules.contract.contract_page import ContractPage

class TestHRSystemE2E:
    
    def test_end_to_end_workflow(self, browser):
        # 1. Login
        login_page = LoginPage(browser)
        login_page.login("admin", "123456")
        
        # 2. Add Employee
        employee_page = EmployeePage(browser)
        employee_page.create_employee(
            full_name="Nguyễn Văn Test Tự Động",
            birth_date="1995-05-15",
            address="123 Automation Street",
            email="test.automation@company.com",
            phone="0987654321"
        )
        
        # 3. Add Work History
        work_history_page = WorkHistoryPage(browser)
        work_history_page.add_work_history(
            title="Thăng chức Quản lý Test",
            from_dept="Phòng Kỹ Thuật",
            to_dept="Phòng QA/QC",
            from_pos="Nhân viên Test",
            to_pos="Trưởng phòng Test",
            desc="Được thăng chức do hoàn thành xuất sắc hệ thống automation."
        )
        
        # 4. Create KPI Evaluation
        kpi_page = KpiPage(browser)
        kpi_page.create_kpi(
            period="Q2 2026",
            feedback="Nhân sự có năng lực tốt, áp dụng thành công Automation Test cho dự án."
        )
        
        # 5. Add Contract
        contract_page = ContractPage(browser)
        contract_page.add_contract(contract_num="HD-AUTO-2026-001")
        
        print("End-to-End workflow completed successfully!")

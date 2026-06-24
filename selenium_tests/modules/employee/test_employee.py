import pytest
import json
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from modules.login.login_page import LoginPage
from modules.employee.employee_page import EmployeePage

with open(os.path.join(os.path.dirname(__file__), 'data.json'), 'r', encoding='utf-8') as f:
    test_data = json.load(f)

class TestEmployee:
    @pytest.mark.parametrize("data", test_data, ids=[item["id"] for item in test_data])
    def test_add_employee_scenarios(self, browser, data):
        login_page = LoginPage(browser)
        login_page.login("admin", "123456")
        
        employee_page = EmployeePage(browser)
        try:
            employee_page.create_employee(
                full_name=data["fullName"],
                birth_date=data["birthDate"],
                address=data["address"],
                email=data["email"],
                phone=data["phoneNumber"]
            )
            if data.get("expected") == "success":
                assert "/employees" in browser.current_url
            else:
                assert "/employees" not in browser.current_url
        except Exception as e:
            if data.get("expected") == "success":
                pytest.fail(f"Failed unexpectedly: {e}")
            else:
                pass

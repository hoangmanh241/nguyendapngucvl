import pytest
import json
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from modules.login.login_page import LoginPage
from modules.contract.contract_page import ContractPage

with open(os.path.join(os.path.dirname(__file__), 'data.json'), 'r', encoding='utf-8') as f:
    test_data = json.load(f)

class TestContract:
    @pytest.mark.parametrize("data", test_data, ids=[item["id"] for item in test_data])
    def test_add_contract_scenarios(self, browser, data):
        login_page = LoginPage(browser)
        login_page.login("admin", "123456")
        
        contract_page = ContractPage(browser)
        try:
            contract_page.add_contract(
                contract_num=data["contractNum"]
            )
            if data.get("expected") == "success":
                assert "/contracts" in browser.current_url
            else:
                assert "/contracts" not in browser.current_url
        except Exception as e:
            if data.get("expected") == "success":
                pytest.fail(f"Failed unexpectedly: {e}")
            else:
                pass

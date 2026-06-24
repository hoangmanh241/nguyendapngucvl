import pytest
import json
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from modules.login.login_page import LoginPage
from modules.kpi.kpi_page import KpiPage

with open(os.path.join(os.path.dirname(__file__), 'data.json'), 'r', encoding='utf-8') as f:
    test_data = json.load(f)

class TestKPI:
    @pytest.mark.parametrize("data", test_data, ids=[item["id"] for item in test_data])
    def test_create_kpi_scenarios(self, browser, data):
        login_page = LoginPage(browser)
        login_page.login("admin", "123456")
        
        kpi_page = KpiPage(browser)
        try:
            kpi_page.create_kpi(
                period=data["period"],
                feedback=data["feedback"]
            )
            if data.get("expected") == "success":
                assert "/kpi" in browser.current_url
            else:
                assert "/kpi" not in browser.current_url
        except Exception as e:
            if data.get("expected") == "success":
                pytest.fail(f"Failed unexpectedly: {e}")
            else:
                pass

import pytest
import json
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from modules.login.login_page import LoginPage
from modules.work_history.work_history_page import WorkHistoryPage

with open(os.path.join(os.path.dirname(__file__), 'data.json'), 'r', encoding='utf-8') as f:
    test_data = json.load(f)

class TestWorkHistory:
    @pytest.mark.parametrize("data", test_data, ids=[item["id"] for item in test_data])
    def test_add_work_history_scenarios(self, browser, data):
        login_page = LoginPage(browser)
        login_page.login("admin", "123456")
        
        work_history_page = WorkHistoryPage(browser)
        try:
            work_history_page.add_work_history(
                title=data["title"],
                from_dept=data["from_dept"],
                to_dept=data["to_dept"],
                from_pos=data["from_pos"],
                to_pos=data["to_pos"],
                desc=data["desc"]
            )
            if data.get("expected") == "success":
                assert "/work-histories" in browser.current_url
            else:
                assert "/work-histories" not in browser.current_url
        except Exception as e:
            if data.get("expected") == "success":
                pytest.fail(f"Failed unexpectedly: {e}")
            else:
                pass

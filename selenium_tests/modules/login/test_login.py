import pytest
import json
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from modules.login.login_page import LoginPage

with open(os.path.join(os.path.dirname(__file__), 'data.json'), 'r', encoding='utf-8') as f:
    test_data = json.load(f)

class TestLogin:
    @pytest.mark.parametrize("data", test_data, ids=[item["id"] for item in test_data])
    def test_login_scenarios(self, browser, data):
        login_page = LoginPage(browser)
        try:
            login_page.login(data["username"], data["password"])
            if data["expected"] == "success":
                assert "login" not in browser.current_url, f"Expected success but remained on login for {data['id']}"
            else:
                assert "login" in browser.current_url, f"Expected fail but logged in for {data['id']}"
        except Exception as e:
            if data["expected"] == "success":
                pytest.fail(f"Login failed unexpectedly for {data['id']}: {str(e)}")
            else:
                pass

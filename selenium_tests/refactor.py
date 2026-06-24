import os
import shutil
import re

base_dir = r"c:\Users\admin\Desktop\New folder\nguyen\selenium_tests"

os.makedirs(os.path.join(base_dir, "core"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "modules", "login"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "modules", "employee"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "modules", "work_history"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "modules", "kpi"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "modules", "contract"), exist_ok=True)

src = os.path.join(base_dir, "pages", "base_page.py")
dst = os.path.join(base_dir, "core", "base_page.py")
if os.path.exists(src):
    shutil.move(src, dst)

def move_module(feat, page_name, test_name):
    src_page = os.path.join(base_dir, "pages", f"{page_name}_page.py")
    src_test = os.path.join(base_dir, "tests", f"test_{test_name}.py")
    src_data = os.path.join(base_dir, "tests", "data", f"{feat}.json")
    dst_dir = os.path.join(base_dir, "modules", feat)
    
    if os.path.exists(src_page): shutil.move(src_page, os.path.join(dst_dir, f"{feat}_page.py"))
    if os.path.exists(src_test): shutil.move(src_test, os.path.join(dst_dir, f"test_{feat}.py"))
    if os.path.exists(src_data): shutil.move(src_data, os.path.join(dst_dir, "data.json"))

move_module("login", "login", "01_login")
move_module("employee", "employee", "02_employee")
move_module("work_history", "work_history", "03_work_history")
move_module("kpi", "kpi", "04_kpi")
move_module("contract", "contract", "05_contract")

try: os.rmdir(os.path.join(base_dir, "pages", "__pycache__"))
except: pass
try: os.rmdir(os.path.join(base_dir, "pages"))
except: pass
try: os.rmdir(os.path.join(base_dir, "tests", "data"))
except: pass

# Replace imports
for root, _, files in os.walk(os.path.join(base_dir, "modules")):
    for f in files:
        if f.endswith("_page.py"):
            p = os.path.join(root, f)
            with open(p, "r", encoding="utf-8") as file: content = file.read()
            content = content.replace("from pages.base_page import BasePage", "from core.base_page import BasePage")
            with open(p, "w", encoding="utf-8") as file: file.write(content)

for root, _, files in os.walk(os.path.join(base_dir, "modules")):
    for f in files:
        if f.startswith("test_") and f.endswith(".py"):
            p = os.path.join(root, f)
            with open(p, "r", encoding="utf-8") as file: content = file.read()
            content = content.replace("from pages.login_page import LoginPage", "from modules.login.login_page import LoginPage")
            content = content.replace("from pages.employee_page import EmployeePage", "from modules.employee.employee_page import EmployeePage")
            content = content.replace("from pages.work_history_page import WorkHistoryPage", "from modules.work_history.work_history_page import WorkHistoryPage")
            content = content.replace("from pages.kpi_page import KpiPage", "from modules.kpi.kpi_page import KpiPage")
            content = content.replace("from pages.contract_page import ContractPage", "from modules.contract.contract_page import ContractPage")
            content = re.sub(r"'data',\s*'\w+\.json'", "'data.json'", content)
            content = content.replace("os.path.dirname(os.path.abspath(__file__))", "os.path.dirname(os.path.dirname(os.path.abspath(__file__)))")
            with open(p, "w", encoding="utf-8") as file: file.write(content)

e2e = os.path.join(base_dir, "tests", "test_e2e_workflow.py")
if os.path.exists(e2e):
    with open(e2e, "r", encoding="utf-8") as file: content = file.read()
    content = content.replace("from pages.login_page import LoginPage", "from modules.login.login_page import LoginPage")
    content = content.replace("from pages.employee_page import EmployeePage", "from modules.employee.employee_page import EmployeePage")
    content = content.replace("from pages.work_history_page import WorkHistoryPage", "from modules.work_history.work_history_page import WorkHistoryPage")
    content = content.replace("from pages.kpi_page import KpiPage", "from modules.kpi.kpi_page import KpiPage")
    content = content.replace("from pages.contract_page import ContractPage", "from modules.contract.contract_page import ContractPage")
    with open(e2e, "w", encoding="utf-8") as file: file.write(content)

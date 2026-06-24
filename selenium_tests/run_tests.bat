@echo off
setlocal
cd /d "%~dp0"

echo ==========================================
echo    HR MANAGEMENT - AUTOMATION TEST MENU
echo ==========================================

if not exist venv (
    echo [!] Khong tim thay moi truong venv. Dang tien hanh cai dat...
    python -m venv venv
    call venv\Scripts\activate.bat
    pip install -r requirements.txt
) else (
    call venv\Scripts\activate.bat
)

:MENU
echo.
echo Vui long chon chuc nang ban muon test:
echo [1] Kiem thu chuc nang Dang nhap (Login)
echo [2] Kiem thu chuc nang Them Nhan vien (Employee)
echo [3] Kiem thu chuc nang Lich su cong tac (Work History)
echo [4] Kiem thu chuc nang Danh gia KPI (KPI)
echo [5] Kiem thu chuc nang Hop dong (Contract)
echo [A] Chay TOAN BO he thong (All modules)
echo [E] Chay luong co ban Happy Path End-to-End (E2E)
echo [Q] Thoat (Quit)
echo.

set /p choice="Nhap lua chon cua ban (1-5, A, E, Q): "

if /I "%choice%"=="1" goto TEST_LOGIN
if /I "%choice%"=="2" goto TEST_EMP
if /I "%choice%"=="3" goto TEST_WH
if /I "%choice%"=="4" goto TEST_KPI
if /I "%choice%"=="5" goto TEST_CON
if /I "%choice%"=="A" goto TEST_ALL
if /I "%choice%"=="E" goto TEST_E2E
if /I "%choice%"=="Q" goto END

echo Lua chon khong hop le! Vui long thu lai.
goto MENU

:TEST_LOGIN
echo.
echo Dang chay Kiem thu Dang nhap...
pytest modules/login/test_login.py -v --html=reports/report_login.html --self-contained-html
goto END

:TEST_EMP
echo.
echo Dang chay Kiem thu Them Nhan Vien...
pytest modules/employee/test_employee.py -v --html=reports/report_employee.html --self-contained-html
goto END

:TEST_WH
echo.
echo Dang chay Kiem thu Lich su cong tac...
pytest modules/work_history/test_work_history.py -v --html=reports/report_work_history.html --self-contained-html
goto END

:TEST_KPI
echo.
echo Dang chay Kiem thu KPI...
pytest modules/kpi/test_kpi.py -v --html=reports/report_kpi.html --self-contained-html
goto END

:TEST_CON
echo.
echo Dang chay Kiem thu Hop dong...
pytest modules/contract/test_contract.py -v --html=reports/report_contract.html --self-contained-html
goto END

:TEST_ALL
echo.
echo Dang chay TOAN BO cac chuc nang...
pytest modules -v --html=reports/report_all_modules.html --self-contained-html
goto END

:TEST_E2E
echo.
echo Dang chay luong co ban End-to-End...
pytest tests/test_e2e_workflow.py -v --html=reports/report_e2e.html --self-contained-html
goto END

:END
echo.
echo Hoan tat! Xem ket qua trong thu muc 'reports'.
pause

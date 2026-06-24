# Kịch bản Kiểm thử & Dữ liệu Test (Test Scenarios & Test Data)

Tài liệu này mô tả chi tiết các kịch bản kiểm thử (Test Cases) và bộ dữ liệu mẫu (Test Data) cho 5 chức năng cốt lõi của Hệ thống Quản lý Nhân sự. 

---

## 1. Chức năng Đăng nhập (Login)

### Mục tiêu
Kiểm tra khả năng phân quyền và bảo mật của màn hình đăng nhập.

### Kịch bản & Dữ liệu
| ID | Kịch bản (Scenario) | Username | Password | Kết quả mong đợi (Expected Result) |
|---|---|---|---|---|
| TC_LOG_01 | Đăng nhập thành công với tài khoản Admin | `admin` | `123456` | Chuyển hướng vào Dashboard, menu hiển thị đầy đủ chức năng. |
| TC_LOG_02 | Đăng nhập thành công với tài khoản Quản lý | `quanly` | `123456` | Chuyển hướng vào Dashboard, menu bị ẩn phần cài đặt hệ thống (nếu có). |
| TC_LOG_03 | Đăng nhập thất bại do sai mật khẩu | `admin` | `sai_pass_123` | Hiển thị thông báo lỗi "Đăng nhập thất bại" hoặc "Sai mật khẩu". Không chuyển trang. |
| TC_LOG_04 | Đăng nhập thất bại do bỏ trống trường | `(trống)` | `123456` | HTML5 validation chặn lại, yêu cầu nhập trường Username. |

---

## 2. Chức năng Thêm Nhân Viên (Add Employee)

### Mục tiêu
Kiểm tra tính toàn vẹn của việc lưu trữ thông tin nhân sự mới.

### Kịch bản & Dữ liệu
| ID | Kịch bản (Scenario) | Họ Tên | Ngày Sinh | Địa chỉ | Email | SĐT | Kết quả mong đợi |
|---|---|---|---|---|---|---|---|
| TC_EMP_01 | Thêm nhân viên hợp lệ (Happy Path) | `Trần Thị B` | `1998-02-20` | `456 Đường X, Q1` | `tranb@test.com` | `0901234567` | Tạo thành công, chuyển về danh sách NV, hiện tên Trần Thị B. |
| TC_EMP_02 | Tên chứa ký tự đặc biệt/Số | `Nguyễn Văn 123@!` | `1990-01-01` | `HN` | `test@test.com` | `0988` | Hệ thống báo lỗi họ tên không hợp lệ (Nếu backend có validation). |
| TC_EMP_03 | Thêm nhân viên chưa đủ 18 tuổi | `Lê Văn Nhí` | `2015-10-10` | `HCM` | `nhi@test.com` | `0988111222` | Báo lỗi "Nhân viên phải trên 18 tuổi" (Dành cho Negative Test). |
| TC_EMP_04 | Bỏ trống các trường bắt buộc | `(trống)` | `(trống)` | `HCM` | `(trống)` | `0988111222` | Form không cho submit, báo đỏ ở các ô bắt buộc. |

---

## 3. Thêm Mốc Quá Trình Làm Việc (Add Work History)

### Mục tiêu
Đảm bảo luồng thăng tiến, thuyên chuyển của nhân viên được ghi nhận.

### Kịch bản & Dữ liệu
| ID | Kịch bản (Scenario) | Nhân Viên | Ngày Sự Kiện | Loại | Tiêu đề | Chức vụ mới | Kết quả mong đợi |
|---|---|---|---|---|---|---|---|
| TC_WH_01 | Ghi nhận Thăng chức (Happy Path) | `Trần Thị B` | `Ngày hiện tại` | `Thăng chức` | `Lên Trưởng Nhóm` | `Trưởng nhóm` | Lưu thành công, thẻ lịch sử hiện lên ở dưới danh sách. |
| TC_WH_02 | Ghi nhận Kỷ luật | `Trần Thị B` | `Ngày hiện tại` | `Kỷ luật` | `Đi trễ nhiều lần` | `(Giữ nguyên)` | Lưu thành công với tag badge cảnh báo (Kỷ luật). |

---

## 4. Tạo Đánh Giá KPI (Create KPI Evaluation)

### Mục tiêu
Kiểm tra việc lưu điểm số hiệu suất và nhận xét.

### Kịch bản & Dữ liệu
| ID | Kịch bản (Scenario) | Nhân Viên | Kỳ Đánh Giá | Nhận Xét | Điểm (Score) | Kết quả mong đợi |
|---|---|---|---|---|---|---|
| TC_KPI_01 | Đánh giá xuất sắc | `Trần Thị B` | `Q3-2026` | `Làm việc xuất sắc` | Điểm tuyệt đối (10) | Lưu thành công, tổng điểm hiển thị là 10. |
| TC_KPI_02 | Đánh giá kém cần cố gắng | `Trần Thị B` | `Q3-2026` | `Thường chậm deadline`| Điểm thấp (4) | Lưu thành công, tổng điểm hiển thị là 4. |

---

## 5. Thêm Hợp Đồng (Add Contract)

### Mục tiêu
Quản lý hợp đồng lao động và thời hạn làm việc.

### Kịch bản & Dữ liệu
| ID | Kịch bản (Scenario) | Số Hợp Đồng | Nhân Viên | Loại HĐ | Ngày Bắt Đầu | Kết quả mong đợi |
|---|---|---|---|---|---|---|
| TC_CON_01 | Hợp đồng Full-time (Không thời hạn) | `HD-2026-FT-01` | `Trần Thị B` | `Full-time` | `Hôm nay` | Tạo thành công hợp đồng không có ngày kết thúc. |
| TC_CON_02 | Hợp đồng Thử việc (Có thời hạn) | `HD-2026-PRO-01`| `Trần Thị B` | `Probation` | `Hôm nay` | Tạo thành công hợp đồng, thời hạn tự động kết thúc sau 2 tháng (nếu có logic). |
| TC_CON_03 | Trùng số hợp đồng | `HD-2026-FT-01` | `Trần Thị B` | `Part-time` | `Ngày mai` | Backend báo lỗi "Số hợp đồng đã tồn tại" (Negative test). |

---

## 💡 Đề xuất Nâng cấp (Data-Driven Testing)
Thay vì code "cứng" (hardcode) dữ liệu vào trong file test như hiện tại, chúng ta có thể tạo một file `test_data.json` hoặc `test_data.csv` chứa toàn bộ dữ liệu của các kịch bản trên.
Selenium sẽ tự động đọc file này và chạy lặp đi lặp lại qua tất cả các trường hợp (Happy path -> Edge cases -> Negative cases). Phương pháp này gọi là **Data-Driven Testing (DDT)**.

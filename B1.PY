# CODE CŨ
print (" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG --- ")

# Vòng lặp chạy 3 lần dể nhập Lương cho 3 nhân viên
for employee_number in range(1, 4):

# Khởi tạo chiếc hộp dựng tổng tiền
 total_budget = 0

print ("Đang xử lý nhân viên số", employee_number)
# Nhập mức Lương
salary = int(input(" Nhập mức Lương (VNĐ): "))

# Thực hiện thao tác cộng dồn tiền vào chiếc hộp
total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print (" KET QUA: TONG NGAN SACH CAN CHUAN BI LA:", total_budget, "VND") 
# Phân tích lỗi:
# Lỗi khởi tạo total_budget: Biến total_budget được khởi tạo lại bằng 0 ở mỗi lần lặp.
# Điều này có nghĩa là mỗi lần nhập lương cho nhân viên mới, giá trị cũ của total_budget bị mất, và chỉ giữ lại giá trị của lần nhập cuối cùng.
# Lỗi logic kinh điển:
# Phạm vi (scope) của biến: Do total_budget được khởi tạo bên trong vòng lặp, nó không giữ giá trị tích lũy qua các lần lặp.
# Gán giá trị thay vì cộng dồn: Việc sử dụng phép gán = thay vì cộng dồn += trong vòng lặp khiến cho giá trị trước đó bị ghi đè.

# SỬA CODE
print(" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG --- ")

# Khởi tạo biến total_budget bên ngoài vòng lặp để tích lũy giá trị
total_budget = 0  

# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):
    print("Đang xử lý nhân viên số", employee_number)
    
    # Nhập mức lương cho nhân viên
    salary = int(input("Nhập mức lương (VNĐ): "))
    
    # Cộng dồn mức lương vào total_budget
    total_budget += salary  # Sử dụng toán tử cộng dồn

# Sau khi nhập xong cả 3 nhân viên, in tổng tiền ra màn hình
print("KET QUA: TONG NGAN SACH CAN CHUAN BI LA:", total_budget, "VND") 
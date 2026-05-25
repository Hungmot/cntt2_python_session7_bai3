raw_data = " eMP-001; Nguyen Nam Hung ;0981431605;sale | Emp-002; Nguyen Hong Bao; 0912-345-678 ; mkt | EMP-003 ; Le Van thuan ; 0378079723 ; IT "

def normalize_phone(phone):
    phone = phone.replace("-", "").strip()
    if phone.isdigit():
        return "******" + phone[6:]
    else:
        return "Invalid Format"

def normalize_data(raw_data):
    employees = []
    records = raw_data.strip().split("|")
    for record in records:
        parts = record.strip().split(";")
        emp_id = parts[0].strip().upper()
        name = parts[1].strip().title()
        phone = normalize_phone(parts[2].strip())
        dept = parts[3].strip().upper()
        employees.append((emp_id, name, phone, dept))
    return employees

def print_report(employees):
    print(f"{'ID':<10}{'Name':<20}{'Phone':<20}{'Dept':<10}")
    for emp in employees:
        print(f"{emp[0]:<10}{emp[1]:<20}{emp[2]:<20}{emp[3]:<10}")

def search_employee(employees, emp_id):
    emp_id = emp_id.strip().upper()
    for emp in employees:
        if emp[0] == emp_id:
            print(f"ID: {emp[0]}, Name: {emp[1]}, Phone: {emp[2]}, Dept: {emp[3]}")
            return
    print("Không tìm thấy nhân viên")

while True:
    print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    choice = input("Nhập lựa chọn: ")
    if choice == "1":
        print(raw_data)
    elif choice == "2":
        employees = normalize_data(raw_data)
        print_report(employees)
    elif choice == "3":
        employees = normalize_data(raw_data)
        emp_id = input("Nhập mã nhân viên: ")
        search_employee(employees, emp_id)
    elif choice == "4":
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

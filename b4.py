#Giải pháp
#Dùng split("|") để tách dữ liệu.
#Dùng strip() để xóa khoảng trắng dư.
#Dùng:
#title() chuẩn hóa họ tên và khóa học
#upper() chuẩn hóa mã học viên
#lower() chuẩn hóa email
#Kiểm tra:
#len(parts) != 4 → dữ liệu sai
#"@" not in email → email không hợp lệ
#len(student_code) < 5 → mã học viên không hợp lệ
#Dùng replace(" ", "-") để tạo mã xác nhận.

quantity = int(input("Nhập số lượng phiếu đăng ký: "))

if quantity <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")

else:
    for i in range(quantity):
        print(f"\nNhập phiếu đăng ký thứ {i + 1}")
        registration = input("Nhập dữ liệu (Họ tên | Khóa học | Mã HV | Email): ")

        parts = registration.split("|")

        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()
        student_code = parts[2].strip().upper()
        email = parts[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirm_code = (student_code + "_" + course_name.upper().replace(" ", "-"))

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", student_name)
        print("Khóa học:", course_name)
        print("Mã học viên:", student_code)
        print("Email:", email)
        print("Mã xác nhận:", confirm_code)
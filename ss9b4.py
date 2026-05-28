# 1. Phân tích và thiết kế giải pháp
# 1.1. Phân tích Input / Output
# Input

# Người dùng nhập dữ liệu từ bàn phím:

# Dữ liệu	Kiểu dữ liệu	Ví dụ
# Lựa chọn menu	string	"1"
# Mã đơn hàng	string	"ge001"
# Trạng thái đơn hàng	string	"pending"
# Vị trí cần sửa/xóa	string	"2" hoặc "abc"
# Output

# Chương trình hiển thị:

# Danh sách đơn hàng
# Kết quả thêm / sửa / xóa
# Thống kê số lượng đơn hàng
# Thông báo lỗi khi dữ liệu không hợp lệ

# Ví dụ:

# 1. GE001 - PENDING
# 2. GE002 - DELIVERING

# Hoặc:

# Không tồn tại đơn hàng ở vị trí này!
# 1.2. Đề xuất giải pháp
# Cấu trúc dữ liệu

# Sử dụng list để lưu danh sách đơn hàng:

# order_list = [
#     "GE001 - PENDING",
#     "GE002 - DELIVERING"
# ]

# Mỗi phần tử là một chuỗi có định dạng:

# "MÃ_ĐƠN_HÀNG - TRẠNG_THÁI"
# Các hàm và phương thức sử dụng
# Hàm / phương thức	Công dụng
# append()	thêm đơn hàng
# pop()	xóa đơn hàng
# split()	tách trạng thái
# strip()	xóa khoảng trắng
# upper()	chuyển chữ hoa
# isdigit()	kiểm tra nhập số
# len()	lấy số lượng phần tử
# Kiểm tra dữ liệu hợp lệ
# Kiểm tra menu hợp lệ
# if choice not in ["1", "2", "3", "4"]:
# Kiểm tra vị trí hợp lệ

# Điều kiện hợp lệ:

# position.isdigit()

# và:

# 1 <= position <= len(order_list)
# Chuẩn hóa dữ liệu

# Khi nhập mã đơn hàng và trạng thái:

# order_code = order_code.strip().upper()
# status = status.strip().upper()

# Sau đó ghép:

# full_order = f"{order_code} - {status}"
# 1.3. Thiết kế thuật toán (Pseudocode)
# Khởi tạo danh sách order_list

# Lặp vô hạn:
#     Hiển thị menu chính
#     Nhập lựa chọn

#     Nếu chọn 1:
#         Nếu danh sách rỗng:
#             Thông báo rỗng
#         Ngược lại:
#             Hiển thị danh sách

#     Nếu chọn 2:
#         Lặp menu cập nhật:
#             Hiển thị menu cập nhật
#             Nhập lựa chọn

#             Nếu chọn 1:
#                 Nhập mã đơn
#                 Nhập trạng thái
#                 Chuẩn hóa dữ liệu
#                 Thêm vào list

#             Nếu chọn 2:
#                 Nhập vị trí
#                 Kiểm tra hợp lệ

#                 Nếu hợp lệ:
#                     Nhập dữ liệu mới
#                     Cập nhật phần tử

#             Nếu chọn 3:
#                 Nhập vị trí
#                 Kiểm tra hợp lệ

#                 Nếu hợp lệ:
#                     Xóa đơn hàng
#                     Hiển thị đơn vừa xóa

#             Nếu chọn 4:
#                 Quay lại menu chính

#     Nếu chọn 3:
#         Khởi tạo bộ đếm
#         Duyệt từng đơn hàng
#         Tách trạng thái
#         Tăng bộ đếm
#         Hiển thị kết quả

#     Nếu chọn 4:
#         Thoát chương trình
#         Kết thúc

order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print('''\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
        1. Hiển thị danh sách đơn hàng
        2. Cập nhật danh sách đơn hàng
        3. Thống kê đơn hàng theo trạng thái
        4. Thoát chương trình''')
    choice = input("Nhập lựa chọn: ").strip()

    match choice:
        case "1":
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for index, order in enumerate(order_list, start=1):
                    print(f"{index}. {order}")

        case "2":
            while True:
                print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
                print("1. Thêm đơn hàng mới")
                print("2. Sửa đơn hàng theo vị trí")
                print("3. Xóa đơn hàng theo vị trí")
                print("4. Quay lại menu chính")

                sub_choice = input("Nhập lựa chọn: ").strip()

                match sub_choice:
                    case "1":
                        order_code = input("Nhập mã đơn hàng: ")
                        status = input("Nhập trạng thái đơn hàng: ")

                        order_code = order_code.strip().upper()
                        status = status.strip().upper()

                        new_order = f"{order_code} - {status}"

                        order_list.append(new_order)

                        print("Đã thêm đơn hàng thành công!")

                    case "2":
                        position = input("Nhập vị trí cần sửa: ").strip()

                        if not position.isdigit():
                            print("Vị trí không hợp lệ!")
                        else:
                            position = int(position)

                            if position < 1 or position > len(order_list):
                                print("Không tồn tại đơn hàng ở vị trí này!")
                            else:
                                order_code = input("Nhập mã đơn hàng mới: ")
                                status = input("Nhập trạng thái mới: ")

                                order_code = order_code.strip().upper()
                                status = status.strip().upper()

                                updated_order = f"{order_code} - {status}"
                                order_list[position - 1] = updated_order

                                print("Cập nhật đơn hàng thành công!")

                    case "3":
                        position = input("Nhập vị trí cần xóa: ").strip()

                        if not position.isdigit():
                            print("Vị trí không hợp lệ!")
                        else:
                            position = int(position)
                            if position < 1 or position > len(order_list):
                                print("Không tồn tại đơn hàng ở vị trí này!")
                            else:
                                deleted_order = order_list.pop(position - 1)
                                print(f"Đã xóa đơn hàng: {deleted_order}")

                    case "4":
                        break

                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

        case "3":

            pending_count = 0
            delivering_count = 0
            completed_count = 0
            cancelled_count = 0

            for order in order_list:

                parts = order.split(" - ")

                if len(parts) == 2:

                    status = parts[1]

                    match status:

                        case "PENDING":
                            pending_count += 1
                        case "DELIVERING":
                            delivering_count += 1
                        case "COMPLETED":
                            completed_count += 1
                        case "CANCELLED":
                            cancelled_count += 1

            print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
            print(f"PENDING: {pending_count}")
            print(f"DELIVERING: {delivering_count}")
            print(f"COMPLETED: {completed_count}")
            print(f"CANCELLED: {cancelled_count}")
            print(f"Tổng số đơn hàng: {len(order_list)}")

        # chức năng 4
        case "4":
            print("Thoát chương trình")
            break

        # nhập sai menu
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")